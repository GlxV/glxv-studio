package glxv.demo;

import jdk.jfr.Event;
import jdk.jfr.Name;
import jdk.jfr.StackTrace;

public final class Demo {
    private static final int STEPS = 1 << 23;
    private static final long SEED = 0x1597a4d3L;
    private static volatile long sink;

    @Name("glxv.Batch")
    @StackTrace(false)
    static final class Batch extends Event {
        int index;
        long checksum;
    }

    private static void smoke() {
        long value = Workload.mix(SEED);
        for (int i = 0; i < 3; i++) value = Workload.mix(value, 1000);
        System.out.println("checksum=" + value + " calls=" + Probe.count());
    }

    private static void profile() {
        long x = SEED;
        for (int i = 0; i < 160; i++) {
            Batch batch = new Batch();
            batch.index = i;
            batch.begin();
            x = Workload.mix(x, STEPS);
            batch.end();
            batch.checksum = x;
            batch.commit();
        }
        System.out.println("batches=160 checksum=" + x);
    }

    private static void benchmark() {
        final int warmup = 8;
        final int total = warmup + 15;
        long[] elapsed = new long[total];
        long x = SEED;
        for (int i = 0; i < total; i++) {
            long start = System.nanoTime();
            x = Workload.mix(x, STEPS);
            elapsed[i] = System.nanoTime() - start;
            sink = x;
        }
        // Buffer output until after measurements. One row per complete batch.
        System.out.println("phase,iteration,elapsed_ns,operations");
        for (int i = 0; i < total; i++) {
            String phase = i < warmup ? "warmup" : "measure";
            System.out.println(phase + "," + i + "," + elapsed[i] + "," + STEPS);
        }
        System.out.println("checksum=" + sink);
    }

    public static void main(String[] args) {
        if (args.length != 1) throw new IllegalArgumentException("one mode required");
        switch (args[0]) {
            case "smoke" -> smoke();
            case "profile" -> profile();
            case "bench" -> benchmark();
            default -> throw new IllegalArgumentException("unknown mode");
        }
    }
}
