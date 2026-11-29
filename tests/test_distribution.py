"""Check installed CSS dependencies and exercise the Unix installer in isolation."""
import os
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
import unittest
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]


class DistributionTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.base = Path(self.tmp.name)

    @unittest.skipIf(os.name == 'nt', 'Bash installer is for macOS/Linux')
    def test_install_preserves_other_themes_backs_up_bridge_and_copies_dependencies(self):
        target = self.base / 'custom themes'
        target.mkdir()
        (target / 'other.css').write_text('user theme')
        (target / 'github.user.css').write_text('user bridge')
        result = subprocess.run(['bash', str(ROOT / 'install.sh'), str(target)], cwd=self.base,
                                capture_output=True, text=True, timeout=30)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual((target / 'other.css').read_text(), 'user theme')
        self.assertEqual((target / 'github.user.css.bak').read_text(), 'user bridge')
        self.assertIn('visonic-streamer-nebula.css', (target / 'github.user.css').read_text())
        documented = set(re.findall(r'`([\w-]+\.css)`', (ROOT / 'README.md').read_text()))
        installed_themes = {p.name for p in target.glob('*.css') if p.name not in ('other.css', 'github.user.css', 'github.user.css.bak')}
        self.assertEqual(installed_themes, documented)
        self.assertEqual(len(installed_themes), 21)
        # Verify custom-fonts
        for font_file in ROOT.glob('custom-fonts/*'):
            installed_font = target / 'custom-fonts' / font_file.name
            self.assertTrue(installed_font.is_file(), f'Missing font file: {installed_font}')
            self.assertEqual(installed_font.read_bytes(), font_file.read_bytes())
        for source in [*ROOT.glob('themes/*.css'), *ROOT.glob('visonic-fonts/**/*.css')]:
            installed = target / source.relative_to(ROOT / 'themes' if source.parent.name == 'themes' else ROOT)
            self.assertEqual(installed.read_bytes(), source.read_bytes())
            text = re.sub(r'/\*.*?\*/', '', source.read_text(), flags=re.S)
            # Consume a complete quoted data URL, including SVG's nested url().
            refs = [next((value for value in match if value), '') for match in
                    re.findall(r'url\(\s*(?:"([^"]*)"|\'([^\']*)\'|([^)]*))\s*\)', text)]
            refs += re.findall(r'@import\s+[\'"]([^\'"]+)', text)
            for ref in refs:
                url = urlsplit(ref)
                if not url.scheme and not url.netloc and url.path and not ref.startswith('#'):
                    self.assertTrue((installed.parent / unquote(url.path)).is_file(), f'{installed.name}: missing {ref}')

    @unittest.skipIf(os.name == 'nt', 'Bash installer is for macOS/Linux')
    def test_linux_uses_xdg_config_home(self):
        bin_dir = self.base / 'bin'
        bin_dir.mkdir()
        uname = bin_dir / 'uname'
        uname.write_text('#!/bin/sh\nprintf "Linux\\n"\n')
        uname.chmod(0o755)
        config = self.base / 'xdg config'
        env = dict(os.environ, PATH=str(bin_dir) + os.pathsep + os.environ['PATH'], XDG_CONFIG_HOME=str(config))
        result = subprocess.run(['bash', str(ROOT / 'install.sh')], env=env, capture_output=True, text=True, timeout=30)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertTrue((config / 'Typora/themes/visonic-streamer-nebula.css').is_file())

    @unittest.skipIf(os.name == 'nt', 'Bash installer is for macOS/Linux')
    def test_empty_distribution_fails_before_creating_target(self):
        shutil.copy2(ROOT / 'install.sh', self.base / 'install.sh')
        (self.base / 'themes').mkdir()
        (self.base / 'visonic-fonts').mkdir()
        (self.base / 'custom-fonts').mkdir()
        target = self.base / 'must not exist'
        result = subprocess.run(['bash', str(self.base / 'install.sh'), str(target)], capture_output=True, text=True, timeout=30)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('No theme CSS files', result.stderr)
        self.assertFalse(target.exists())


    @unittest.skipIf(os.name == 'nt', 'Bash installer is for macOS/Linux')
    def test_missing_custom_fonts_fails(self):
        shutil.copy2(ROOT / 'install.sh', self.base / 'install.sh')
        (self.base / 'themes').mkdir()
        (self.base / 'themes' / 'test.css').write_text('/* test */')
        (self.base / 'visonic-fonts').mkdir()
        target = self.base / 'must not exist'
        result = subprocess.run(['bash', str(self.base / 'install.sh'), str(target)], capture_output=True, text=True, timeout=30)
        self.assertNotEqual(result.returncode, 0)
        self.assertIn('Missing custom-fonts', result.stderr)
        self.assertFalse(target.exists())

    def test_css_quality_and_accessibility_invariants(self):
        css_keywords = {
            'none', 'infinite', 'normal', 'reverse', 'alternate', 'alternate-reverse',
            'forwards', 'backwards', 'both', 'running', 'paused', 'ease', 'ease-in',
            'ease-out', 'ease-in-out', 'linear', 'step-start', 'step-end', 'initial',
            'inherit', 'unset', 'revert', '!important'
        }
        masterpiece = {
            'cyberpunk-neon.css', 'kyoto-paper.css', 'obsidian-gold.css',
            'pure-cobalt.css', 'spatial-aurora.css', 'synthwave-retro.css'
        }
        non_nebula_streamers = {
            'visonic-streamer-ember.css', 'visonic-streamer-frost.css',
            'visonic-streamer-matrix.css', 'visonic-streamer-sakura.css',
            'visonic-streamer-sunset.css'
        }

        theme_files = sorted((ROOT / 'themes').glob('*.css'))
        self.assertEqual(len(theme_files), 21)

        for path in theme_files:
            name = path.name
            raw = path.read_text(encoding='utf-8')
            clean = re.sub(r'/\*.*?\*/', '', raw, flags=re.S)

            # 1. Balanced braces across full file
            self.assertEqual(clean.count('{'), clean.count('}'), f'{name}: unbalanced braces')

            # 2. Accessibility & print rules present
            self.assertIn('prefers-reduced-motion', clean, f'{name}: missing prefers-reduced-motion')
            self.assertIn('@media print', clean, f'{name}: missing @media print')

            # 3. No broken `content { ... left: 0` or `display: flex` on headings
            self.assertIsNone(re.search(r'(?m)^\s*content\s*\{[^}]*left\s*:\s*0', clean), f'{name}: content left:0 override')
            self.assertIsNone(re.search(r'#write\s+h[1-6][^{]*\{[^}]*display\s*:\s*flex', clean), f'{name}: display:flex on heading')

            # 4. Keyframe integrity (check Visonic layer for Egoism; full file for others)
            check_text = '\n'.join(raw.splitlines()[1:]) if name.startswith('visonic-egoism-') else raw
            check_clean = re.sub(r'/\*.*?\*/', '', check_text, flags=re.S)
            kf_defined = set(re.findall(r'@(?:-[a-z]+-)?keyframes\s+([A-Za-z0-9_-]+)', check_clean))
            used = set()
            for m in re.finditer(r'animation-name\s*:\s*([^;{}]+)', check_clean):
                for part in m.group(1).split(','):
                    tok = part.strip().split()[0] if part.strip() else ''
                    if tok and tok not in css_keywords:
                        used.add(tok.replace('!important', ''))
            for m in re.finditer(r'(?<![a-z-])animation\s*:\s*([^;{}]+)', check_clean):
                val = re.sub(r'cubic-bezier\([^)]*\)|steps\([^)]*\)', '', m.group(1))
                for part in val.split(','):
                    for tok in part.strip().split():
                        tok_clean = tok.replace('!important', '')
                        if not tok_clean or tok_clean in css_keywords or re.match(r'^-?[\d.]+(m?s)?$', tok_clean):
                            continue
                        used.add(tok_clean)
            self.assertEqual(used - kf_defined, set(), f'{name}: undefined keyframes {used - kf_defined}')
            self.assertEqual(kf_defined - used, set(), f'{name}: unused keyframes {kf_defined - used}')

            # 5. Non-Nebula Streamers must not retain Nebula purple polish remnants
            if name in non_nebula_streamers:
                self.assertNotIn('rgba(167, 139, 250', clean, f'{name}: stale Nebula purple remnant')

            # 6. Masterpiece invariants
            if name in masterpiece:
                self.assertIn('.CodeMirror-cursor', clean, f'{name}: missing .CodeMirror-cursor')
                self.assertIn('.md-task-list-item input:checked:before', clean, f'{name}: missing .md-task-list-item checked rule')


if __name__ == '__main__':
    unittest.main()
