import java.nio.file.Path;
import java.util.*;
import jdk.jfr.consumer.*;

/** Read one recording sequentially. Print counts and sampled leaf methods, never event payloads. */
public final class JfrDigest {
    private static final List<String> TYPES = List.of("jdk.ExecutionSample", "jdk.NativeMethodSample",
        "jdk.GarbageCollection", "jdk.GCPhasePause", "jdk.ObjectAllocationSample",
        "jdk.Compilation", "jdk.JavaMonitorEnter", "jdk.ThreadPark", "jdk.FileRead",
        "jdk.FileWrite", "jdk.SocketRead", "jdk.SocketWrite", "jdk.DataLoss");

    public static void main(String[] args) throws Exception {
        if (args.length < 1 || args.length > 2)
            throw new IllegalArgumentException("java JfrDigest.java recording.jfr [custom.event]");
        var counts = new LinkedHashMap<String, Long>();
        for (String type : TYPES) counts.put(type, 0L);
        if (args.length == 2) counts.put(args[1], 0L);
        Map<String, Long> samples = new HashMap<>();
        long longestPause = 0, missingStack = 0, events = 0;
        try (var input = new RecordingFile(Path.of(args[0]))) {
            while (input.hasMoreEvents()) {
                RecordedEvent event = input.readEvent();
                events++;
                String type = event.getEventType().getName();
                counts.computeIfPresent(type, (k, n) -> n + 1);
                if (type.equals("jdk.GCPhasePause"))
                    longestPause = Math.max(longestPause, event.getDuration().toNanos());
                if (!type.equals("jdk.ExecutionSample")) continue;
                var stack = event.getStackTrace();
                if (stack == null || stack.getFrames().isEmpty() || stack.getFrames().get(0).getMethod() == null) {
                    missingStack++;
                    continue;
                }
                var method = stack.getFrames().get(0).getMethod();
                String key = method.getType().getName() + "." + method.getName() + method.getDescriptor();
                samples.merge(key, 1L, Long::sum);
            }
        }
        if (events == 0) throw new IllegalArgumentException("no events");
        System.out.println("events=" + events);
        counts.forEach((name, count) -> System.out.println(name + "=" + count));
        if (counts.get("jdk.GCPhasePause") > 0)
            System.out.printf(Locale.ROOT, "max_gc_pause_ms=%.3f%n", longestPause / 1e6);
        System.out.println("execution_samples_without_stack=" + missingStack);
        if (samples.isEmpty()) System.out.println("No usable jdk.ExecutionSample stacks");
        samples.entrySet().stream().sorted(Map.Entry.<String, Long>comparingByValue().reversed()
                .thenComparing(Map.Entry.comparingByKey())).limit(8)
                .forEach(e -> System.out.println("leaf " + e.getValue() + " " + e.getKey()));
    }
}
