package glxv.probe;

import java.lang.instrument.ClassFileTransformer;
import java.lang.instrument.Instrumentation;
import java.net.URI;
import java.security.ProtectionDomain;
import org.objectweb.asm.*;

public final class DemoAgent implements ClassFileTransformer {
    private static final String TARGET = "glxv/demo/Workload";
    private final URI expected;
    private final ClassLoader allowed;

    DemoAgent(URI expected, ClassLoader allowed) {
        this.allowed = allowed;
        this.expected = expected;
    }

    public static void premain(String mode, Instrumentation instrumentation) throws Exception {
        if (!"demo".equals(mode)) return;
        URI here = DemoAgent.class.getProtectionDomain().getCodeSource().getLocation().toURI();
        instrumentation.addTransformer(new DemoAgent(here.resolve("demo.jar"), ClassLoader.getSystemClassLoader()), false);
    }

    @Override
    public byte[] transform(ClassLoader loader, String name, Class<?> previous,
                            ProtectionDomain domain, byte[] bytes) {
        if (!TARGET.equals(name) || previous != null || loader != allowed
                || domain == null || domain.getCodeSource() == null
                || domain.getCodeSource().getLocation() == null) return null;
        try {
            if (!expected.equals(domain.getCodeSource().getLocation().toURI())) return null;
            ClassReader reader = new ClassReader(bytes);
            if (!TARGET.equals(reader.getClassName())) return null;
            ClassWriter writer = new ClassWriter(reader, 0);
            var visitor = new ClassVisitor(Opcodes.ASM9, writer) {
                boolean instrumented;

                @Override
                public MethodVisitor visitMethod(int access, String method, String descriptor,
                                                 String signature, String[] exceptions) {
                    MethodVisitor original = super.visitMethod(access, method, descriptor, signature, exceptions);
                    if (!"mix".equals(method) || !"(JI)J".equals(descriptor)
                            || (access & Opcodes.ACC_STATIC) == 0) return original;
                    return new MethodVisitor(Opcodes.ASM9, original) {
                        @Override
                        public void visitCode() {
                            super.visitCode();
                            // No arguments, return value, extra locals or branches.
                            super.visitMethodInsn(Opcodes.INVOKESTATIC, "glxv/demo/Probe", "record", "()V", false);
                            instrumented = true;
                        }
                    };
                }
            };
            reader.accept(visitor, 0);
            return visitor.instrumented ? writer.toByteArray() : null;
        } catch (RuntimeException | java.net.URISyntaxException error) {
            System.err.println("demo probe skipped: " + error.getClass().getSimpleName());
            return null;
        }
    }
}
