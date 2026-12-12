# AVISO TEMPORÁRIO — siee (para o agente DeepAI Code)

> Apagar este arquivo depois de ler e aplicar. Ele existe só para passar o contexto consolidado, não faz parte do projeto.

## Estado atual (12 Dez 2026)

- Repositório: `kevinjkc/siee`, branch `main`, HEAD `96a361e` ("docs(readme): disclose AI-assisted development, add PT-BR summary, update name to siee").
- CI vermelho desde 11 Dez 22:36, só o job `parity` do workflow `tests`.
- Nada foi enviado ao GitHub além deste aviso. A main continua em `96a361e`, mais o commit que adiciona este arquivo.

## O que foi apurado (2 causas, nenhuma é bug do motor)

1. **MANIFEST desatualizado:** o commit `96a361e` editou o `README.md` sem regenerar o `MANIFEST.json`. O job `parity` compara o hash de cada arquivo publicado e reprova. Os 4 jobs de teste passam.
2. **Falha pré-existente no S1:** o teste S1 do `selftest16` falha no layout instalado, também no commit atual sem nenhuma correção. Motivo: o teste só cria as skills de exemplo quando não existe nenhuma skill instalada; no layout instalado já existe a própria `siie`, então ele não cria os exemplos e o plano não encontra skill nenhuma. Não é erro do motor, é da condição do fixture no teste.

## O que já foi feito (pronto, verificado, não enviado)

Duas correções, em 2 commits no branch local `fix/ci-parity` (no workspace do Muse — aplicar pelo diff abaixo, pois o branch não está no GitHub):

1. `MANIFEST.json` com os hashes atualizados + uma frase no `README.md` registrando a regra do processo.
2. `scripts/siie.py`: o fixture do `selftest16` passa a ser criado sempre que as 3 skills de exemplo não estiverem todas presentes. Em máquina com catálogo completo, o comportamento não muda.

Verificação local (Python 3.12.3): `python tools/public-parity-check.py` sai com 0 ("every published file matches the hash it declares" e "installed layout: every suite green"); `selftest` 27 passed, `selftest15` 9 passed, `selftest16` 68 passed, `verify` ok. O CI valida Python 3.9 e 3.12.

## Diff completo para aplicar

```diff
diff --git a/MANIFEST.json b/MANIFEST.json
--- a/MANIFEST.json
+++ b/MANIFEST.json
@@ -6,7 +6,7 @@
-    "README.md": "bc0c140654f111d4c3311a82a9810b2f68d80dba1251fa4115c334b5547efaac",
+    "README.md": "f05f38500996432b4392a6c60716551c4cb2b0be6a981696a7657090546a8e1d",
@@ -18,7 +18,7 @@
-    "scripts/siie.py": "dbed82c27d554e0f2d6363e5219b6fc39f299c682534383f9bf8f80a63f68755",
+    "scripts/siie.py": "1f8ec69f5b43f0edfb735081fbf24efd45f2583eeb46908a4b6a02e0d54f7675",
diff --git a/README.md b/README.md
@@ -108,7 +108,9 @@
-reviewed and verified by hand before publishing.
+reviewed and verified by hand before publishing. Any edit to a file listed in
+`MANIFEST.json` requires regenerating the manifest in the same commit, or the
+parity check fails.
diff --git a/scripts/siie.py b/scripts/siie.py
@@ -3411,7 +3411,9 @@ def selftest16(argv=None):
-        if not any((p / "SKILL.md").exists() for p in dirs if p.is_dir()):
+        have = {p.name for p in dirs if p.is_dir() and (p / "SKILL.md").exists()}
+        need = {"code-review", "test-driven-development", "writing-plans"}
+        if not need <= have:
```

## Depois de aplicar, conferir

- Rodar `python tools/public-parity-check.py` — tem que sair com 0.
- Regra do processo: qualquer edição num arquivo listado no `MANIFEST.json` exige regenerar o manifesto no mesmo commit. O hash é o sha256 do conteúdo com CRLF normalizado para LF (é o que `tools/public-parity-check.py` confere).

## Não precisa refazer

- Não corrigir o MANIFEST nem o S1 de novo, já estão prontos acima.
- Não empurrar nada para a `main` por cima do trabalho em andamento sem combinar com o Kevin.
