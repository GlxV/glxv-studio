import contextlib
import io
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import unittest
import validate


class Isolation(unittest.TestCase):
    def test_worktree_metadata(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root/'.git').write_text('gitdir: fixture')
            (root/'keep').touch()
            self.assertEqual(list(validate.files(root)), [root/'keep'])

    def test_extra_skill_in_installed_plugin(self):
        with tempfile.TemporaryDirectory() as tmp, contextlib.redirect_stdout(io.StringIO()):
            cache = Path(tmp)
            plugin = 'glxv-engineering'
            version = validate.load(validate.ROOT/'plugins'/plugin/'.codex-plugin/plugin.json')['version']
            dst = cache/plugin/version
            shutil.copytree(validate.ROOT/'plugins'/plugin, dst)
            validate.inspect(validate.ROOT, plugin, cache)
            extra = dst/'skills'/'retired'/'SKILL.md'
            extra.parent.mkdir()
            extra.write_text('obsolete')
            with self.assertRaisesRegex(ValueError, 'cache drift'):
                validate.inspect(validate.ROOT, plugin, cache)

    def test_link_scratch(self):
        tool = next(validate.ROOT.glob('plugins/*/skills/*/scripts/coordination.py'))
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            plan = root/'plan'
            plan.write_text('## Task 1\nbody\n')
            out = root/'out'
            out.mkdir()
            alias = root/'alias'
            if sys.platform == 'win32':
                subprocess.run(['powershell','-NoProfile','-Command',
                                'New-Item -ItemType Junction -Path alias -Target ./out'],
                               cwd=root, capture_output=True, check=True)
            else:
                alias.symlink_to(out, target_is_directory=True)
            try:
                p = subprocess.run([sys.executable,tool,'--plan',plan,'--scratch',alias,
                                    '--run-id','run','workspace'],capture_output=True)
                self.assertEqual(p.returncode,2,p.stdout)
                self.assertFalse(list(out.iterdir()))
            finally:
                if alias.is_symlink():
                    alias.unlink()
                else:
                    alias.rmdir()


if __name__=='__main__':
    unittest.main()
