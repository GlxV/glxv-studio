# Como contribuir

Informe versão, sistema, pedido mínimo, comportamento esperado e observado. Substitua dados privados por amostras. Use um canal privado para relatos sensíveis.

## Sincronizar as edições

1. Mantenha duas cópias lado a lado com os nomes das branches. Para corrigir redação, altere só o idioma afetado. Para mudar comportamento, prepare dois pull requests relacionados, um para cada branch. Copie o mesmo script, recurso ou workflow para o outro lado. Traduza descrições, prompts e exemplos nos mesmos arquivos. Preserve comandos, limites, exigências de evidência, condições de segurança, créditos e o idioma de resposta do usuário.
2. Nas releases, atualize o [catálogo](docs/skills.md), versões dos dois plugins e históricos juntos. Preserve o locale.txt de cada idioma. Compare as duas propostas localmente. A CI compara com a outra branch atual. Uma mudança estrutural pode acusar divergência até os dois commits entrarem. Quando permitido, os mantenedores podem enviar as duas revisões juntas com push atômico. Repita as verificações nas duas pontas antes da tag.
3. Revise o significado manualmente. A automação compara caminhos, destinos locais de links, metadados, versões, scripts e recursos. Não comprova a precisão da tradução. Inclua exemplos positivos e negativos, evidências e verificações omitidas. Para mudanças de descoberta use uma sessão nova em perfil descartável.

## Verificações offline

Na pasta `en`, com Python 3.13, PyYAML e Node.js, execute os comandos abaixo. Na pasta `pt-br`, troque a outra cópia por `../en`. Contribuições originais seguem a licença MIT. Documente dependências e permissões.

```sh
python tools/validate.py --peer ../pt-br
python -B -m unittest discover -s examples/cache
python -B -m unittest discover -s examples/jvm -p test_tools.py
python -B -m unittest discover -s tools -p test_validate.py
```
