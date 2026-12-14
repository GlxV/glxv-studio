package glxv.probe;

import glxv.demo.Workload;
import java.security.ProtectionDomain;
import org.junit.jupiter.api.Test;
import static org.junit.jupiter.api.Assertions.*;

final class DemoTest {
    private static final String NAME = "glxv/demo/Workload";
    private final ProtectionDomain origin = Workload.class.getProtectionDomain();
    private final ClassLoader loader = Workload.class.getClassLoader();

    private DemoAgent agent() throws Exception {
        return new DemoAgent(origin.getCodeSource().getLocation().toURI(), loader);
    }

    private byte[] workloadBytes() throws Exception {
        try (var in = Workload.class.getResourceAsStream("Workload.class")) {
            return in.readAllBytes();
        }
    }

    @Test void knownVector() {
        assertEquals(1082269761L, Workload.mix(1, 1));
        assertEquals(17L, Workload.mix(0));
    }

    @Test void boundaries() {
        assertEquals(-5L, Workload.mix(-5, 0));
        assertThrows(IllegalArgumentException.class, () -> Workload.mix(1, -1));
    }

    @Test void composition() {
        long first = Workload.mix(1234, 500);
        assertEquals(Workload.mix(1234, 1500), Workload.mix(first, 1000));
    }

    @Test void ignoresUnrelatedNamesAndLoaders() throws Exception {
        DemoAgent agent = agent();
        byte[] input = workloadBytes();
        assertNull(agent.transform(loader, null, null, origin, input));
        assertNull(agent.transform(loader, "other/Workload", null, origin, input));
        assertNull(agent.transform(null, NAME, null, origin, input));
        assertNull(agent.transform(new ClassLoader(loader) {}, NAME, null, origin, input));
    }

    @Test void filtersSourceAndRedefinition() throws Exception {
        DemoAgent agent = agent();
        byte[] input = workloadBytes();
        assertNull(agent.transform(loader, NAME, Workload.class, origin, input));
        assertNull(agent.transform(loader, NAME, null, null, input));
        assertNull(agent.transform(loader, NAME, null, DemoAgent.class.getProtectionDomain(), input));
    }

    @Test void preservesOriginalBytes() throws Exception {
        byte[] input = workloadBytes();
        byte[] before = input.clone();
        byte[] output = agent().transform(loader, NAME, null, origin, input);
        assertNotNull(output);
        assertTrue(output.length > input.length);
        assertArrayEquals(before, input);
    }
}
