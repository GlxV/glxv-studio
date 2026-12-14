package glxv.demo;

import java.util.concurrent.atomic.AtomicInteger;

public final class Probe {
    private static final AtomicInteger CALLS = new AtomicInteger();
    private Probe() {}

    public static void record() {
        CALLS.incrementAndGet();
    }

    static int count() {
        return CALLS.get();
    }
}
