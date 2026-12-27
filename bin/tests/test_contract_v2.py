import unittest
from pathlib import Path


class Contract(unittest.TestCase):
    def test_normative_sections_and_acceptance(self):
        path = Path(__file__).resolve().parents[2] / "docs/SPEC-V2.md"
        text = path.read_text(encoding="utf8")
        for heading in ['## 1. Layout instalado', '## 2. Entrada do Claude Code', '## 3. Estado da sessão', '## 4. Painel de área', '## 5. Garantias comuns', '## 6. Templates e migração', '## 7. Compatibilidade mínima', '## Registro de aceite']:
            self.assertIn(heading, text)
        self.assertIn("status: approved", text)
        self.assertIn("d92c9e01104da62470c39e5ae0017ae8fe8981f4", text)
