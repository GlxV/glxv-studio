package glxv.demo;

public final class Workload {
    private Workload() {}

    // A dependency chain chosen for repeatability, not for cryptography.
    public static long mix(long x, int steps) {
        if (steps < 0) throw new IllegalArgumentException("negative steps");
        for (int i = 0; i < steps; i++) {
            x ^= x << 13;
            x ^= x >>> 7;
            x ^= x << 17;
        }
        return x;
    }

    // Same name, different descriptor. Must stay uninstrumented.
    public static long mix(long x) {
        return x ^ 17L;
    }
}
