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
        # Seed legacy pre-v1.6.0 theme and font files to verify automatic migration cleanup
        (target / 'visonic-streamer-nebula.css').write_text('legacy nebula')
        (target / 'spatial-aurora.css').write_text('legacy aurora')
        (target / 'custom-fonts').mkdir()
        (target / 'custom-fonts' / 'ShareTechMono.ttf').write_bytes(b'legacy font')
        result = subprocess.run(['bash', str(ROOT / 'install.sh'), str(target)], cwd=self.base,
                                capture_output=True, text=True, timeout=30)
        self.assertEqual(result.returncode, 0, result.stdout + result.stderr)
        self.assertEqual((target / 'other.css').read_text(), 'user theme')
        self.assertFalse((target / 'visonic-streamer-nebula.css').exists())
        self.assertFalse((target / 'spatial-aurora.css').exists())
        self.assertFalse((target / 'custom-fonts' / 'ShareTechMono.ttf').exists())
        self.assertEqual((target / 'github.user.css.bak').read_text(), 'user bridge')
        self.assertIn('streamer-nebula.css', (target / 'github.user.css').read_text())
        documented = set(re.findall(r'`([\w-]+\.css)`', (ROOT / 'README.md').read_text()))
        installed_themes = {p.name for p in target.glob('*.css') if p.name not in ('other.css', 'github.user.css', 'github.user.css.bak')}
        self.assertEqual(installed_themes, documented)
        self.assertEqual(len(installed_themes), 36)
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
        self.assertTrue((config / 'Typora/themes/streamer-nebula.css').is_file())
        self.assertTrue((config / 'Typora/themes/master-aurora-wide.css').is_file())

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

    def test_windows_batch_crlf_and_default_theme(self):
        bat_bytes = (ROOT / '一键安装主题.bat').read_bytes()
        self.assertIn(b'\r\n', bat_bytes)
        bat_text = bat_bytes.decode('utf-8')
        self.assertIn('DEFAULT_THEME=streamer-nebula', bat_text)
        self.assertIn('visonic-streamer-nebula.css', bat_text)
        self.assertIn('spatial-aurora.css', bat_text)

    def test_css_quality_and_accessibility_invariants(self):
        css_keywords = {
            'none', 'infinite', 'normal', 'reverse', 'alternate', 'alternate-reverse',
            'forwards', 'backwards', 'both', 'running', 'paused', 'ease', 'ease-in',
            'ease-out', 'ease-in-out', 'linear', 'step-start', 'step-end', 'initial',
            'inherit', 'unset', 'revert', '!important'
        }
        valid_series_prefixes = ('egoism-', 'glass-', 'master-', 'streamer-')

        theme_files = sorted((ROOT / 'themes').glob('*.css'))
        self.assertEqual(len(theme_files), 36)

        base_files = [p for p in theme_files if not p.name.endswith('-wide.css')]
        wide_files = [p for p in theme_files if p.name.endswith('-wide.css')]
        self.assertEqual(len(base_files), 21)
        self.assertEqual(len(wide_files), 15)

        for path in theme_files:
            name = path.name
            # Typora strict lowercase ASCII filename rule + series prefix rule
            self.assertRegex(name, r'^[a-z0-9-]+\.css$', f'{name}: invalid Typora filename')
            self.assertTrue(name.startswith(valid_series_prefixes), f'{name}: unexpected series prefix')
            raw = path.read_text(encoding='utf-8')
            clean = re.sub(r'/\*.*?\*/', '', raw, flags=re.S)
            self.assertEqual(clean.count('{'), clean.count('}'), f'{name}: unbalanced braces')

        for path in wide_files:
            name = path.name
            base_name = name.replace('-wide.css', '.css')
            self.assertFalse(base_name.startswith('egoism-'), f'{name}: egoism should not have -wide variant')
            self.assertTrue((ROOT / 'themes' / base_name).is_file(), f'{name}: missing base theme {base_name}')
            raw = path.read_text(encoding='utf-8')
            self.assertIn(f'@import "./{base_name}";', raw, f'{name}: missing @import for {base_name}')
            self.assertIn('max-width: 100%', raw, f'{name}: missing widescreen max-width override')

        for path in base_files:
            name = path.name
            raw = path.read_text(encoding='utf-8')
            clean = re.sub(r'/\*.*?\*/', '', raw, flags=re.S)

            # 1. Accessibility & print rules present
            self.assertIn('prefers-reduced-motion', clean, f'{name}: missing prefers-reduced-motion')
            self.assertIn('@media print', clean, f'{name}: missing @media print')

            # 2. No broken `content { ... left: 0` or `display: flex` on headings
            self.assertIsNone(re.search(r'(?m)^\s*content\s*\{[^}]*left\s*:\s*0', clean), f'{name}: content left:0 override')
            self.assertIsNone(re.search(r'#write\s+h[1-6][^{]*\{[^}]*display\s*:\s*flex', clean), f'{name}: display:flex on heading')

            # 3. Keyframe integrity (check Visonic layer for Egoism; full file for others)
            check_text = '\n'.join(raw.splitlines()[1:]) if name.startswith('egoism-') else raw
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

            # 4. Non-Nebula Streamers must not retain Nebula purple remnants
            if name.startswith('streamer-') and name != 'streamer-nebula.css':
                self.assertNotIn('rgba(167, 139, 250', clean, f'{name}: stale Nebula purple remnant')
                if name == 'streamer-indigo.css':
                    self.assertNotIn('#8b5cf6', clean.lower(), 'streamer-indigo.css must not reuse Nebula purple')

            # 5. Master series invariants
            if name.startswith('master-'):
                self.assertIn('.CodeMirror-cursor', clean, f'{name}: missing .CodeMirror-cursor')
                self.assertIn('.md-task-list-item input:checked:before', clean, f'{name}: missing .md-task-list-item checked rule')


if __name__ == '__main__':
    unittest.main()
