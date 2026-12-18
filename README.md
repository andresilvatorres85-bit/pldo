# Análise do PLDO 2027

Acervo de documentos para análise do **Projeto de Lei de Diretrizes Orçamentárias para 2027** (PLN nº 2/2026-CN), da proposta do Poder Executivo até a votação no Plenário do Congresso Nacional.

O repositório é, por enquanto, um acervo de PDFs oficiais. A única ferramenta incluída é um script que extrai o texto dos PDFs e gera um inventário, como ponto de partida para análises.

## Tramitação coberta

| Etapa | Data | Documento |
|---|---|---|
| Envio do projeto pelo Executivo | 15/04/2026 | Exposição de Motivos (EM nº 837/2026), Mensagem nº 303, projeto e Anexos I a VIII |
| Mensagem modificativa | 31/08/2026 | Mensagem nº 730 (inclui o art. 25-A) |
| Propostas de ajuste do MPO à CMO | 2026 | Ofícios SEI nº 3015/2026 e nº 6131/2026 do MPO |
| Apresentação de emendas | 2026 | Recibos e espelhos de emendas (Lexor/CMO) |
| Relatório Preliminar | 11/11/2026 | Parecer (CN) nº 38/2026 e emendas ao Relatório Preliminar |
| Relatório Final na CMO | 2026 | Relatório apresentado (relator: Sen. Eduardo Gomes), complementações de voto e destaques 1 a 34 |
| Votação em Plenário | 17/12/2026 | Adendos de Plenário ao parecer da CMO |

## Estrutura de pastas

```
PLDO 2027/
├── PLDO 2027.pdf                      Texto do projeto de lei (101 p.)
├── Mensagem Presidencial.pdf          Mensagem nº 303, de encaminhamento
├── Exposição de Motivos.pdf           EM nº 837/2026 (MPO)
├── Mensagem modificativa 730.pdf      Alteração do projeto pelo Executivo (art. 166, § 5º, CF)
├── AnexoI.pdf                         Relação dos quadros orçamentários consolidados
├── AnexoII.pdf                        Informações complementares ao PLOA 2027
├── AnexoIII.pdf                       Despesas não sujeitas a limitação de empenho
├── AnexoIV.pdf                        Metas Fiscais (IV.1 a IV.14; 843 p.)
├── AnexoV.pdf                         Riscos Fiscais (134 p.)
├── AnexoVI.pdf                        Objetivos das políticas monetária, creditícia e cambial
├── AnexoVII.pdf                       Imóveis do INCRA disponíveis para alienação
├── AnexoVIII.pdf                      Prioridades e metas (objetivos específicos do PPA)
├── Of3015-2026-MPO.pdf                Ofício do MPO (digitalizado, sem texto)
├── Of6131-2026-MPO.pdf                Ofício SEI nº 6131/2026: propostas de ajuste ao PLN 2/2026
├── Proposta de ajuste - OFICIO SEI 6131-2026-MPO.pdf   Cópia idêntica do arquivo acima
├── Apresentação de emendas/
│   ├── LEGIS-Espelhos-Consolidado.pdf         Espelhos de todas as emendas (1.606 p.)
│   ├── 00306761181_RECIBOS_LDO_DEP_SEN.pdf    Recibos: emendas de deputados e senadores
│   ├── 00306761181_RECIBOS_LDO_BCE.pdf        Recibos: emendas de bancadas estaduais
│   ├── 00306761181_RECIBOS_LDO_CCD.pdf        Recibos: emendas de comissões da Câmara
│   └── 00306761181_RECIBOS_LDO_CSF.pdf        Recibos: emendas de comissões do Senado
├── Elaboração do Relatório Preliminar/
│   ├── Relatório Preliminar Apresentado.pdf   Versão apresentada (digitalizada, sem texto)
│   ├── Relatório Preliminar com emendas.pdf   Relatório Preliminar com parecer às emendas
│   ├── DOC-PAR-382026-...-20261111.pdf        Parecer (CN) nº 38/2026, versão publicada
│   └── emendas_relpre.pdf                     Emendas ao Relatório Preliminar
├── Análise do Relatório pela CMO/
│   ├── Relatório apresentado.pdf              Relatório Final e substitutivo (452 p.)
│   ├── Complementação de voto.pdf             1ª complementação de voto
│   ├── Complementação de voto 2.pdf           2ª complementação (digitalizada, sem texto)
│   └── Espelhos dos Destaques de 1 a 34.pdf   Destaques votados na CMO
└── Votação em Plenário/
    ├── DOC-Adendo-de-Plenario---SF269882553810-20261217.pdf   Adendo de Plenário (18 itens)
    └── DOC-SF261818250032-20261217_assinado.pdf               Adendo de Plenário, versão assinada (16 itens)
scripts/
└── extrair_texto.py                   Extração de texto e inventário dos PDFs
```

## Como executar

Requisitos: Python 3.8 ou mais recente e o `poppler-utils` (que fornece `pdftotext` e `pdfinfo`).

```bash
# Linux (Debian/Ubuntu)
sudo apt install poppler-utils
# macOS
brew install poppler

# Na raiz do repositório:
python3 scripts/extrair_texto.py
```

O script grava em `texto/` um `.txt` para cada PDF, na mesma estrutura de pastas, e o arquivo `texto/inventario.csv` com páginas, tamanho, número de palavras e um aviso para PDFs sem camada de texto. A pasta `texto/` é gerada e fica fora do Git (`.gitignore`). Leva cerca de 10 segundos.

Opções: `--origem` (pasta dos PDFs, padrão `PLDO 2027`) e `--destino` (pasta de saída, padrão `texto`).

## Observações sobre os dados

- **PDFs digitalizados, sem texto:** `Of3015-2026-MPO.pdf`, `Relatório Preliminar Apresentado.pdf` e `Complementação de voto 2.pdf`. Precisam de OCR (por exemplo, `ocrmypdf -l por`) antes de qualquer análise textual.
- **Duplicata:** `Of6131-2026-MPO.pdf` e `Proposta de ajuste - OFICIO SEI 6131-2026-MPO.pdf` são o mesmo arquivo (mesmo hash MD5).
- **Adendos de Plenário:** os dois arquivos em `Votação em Plenário/` não são idênticos. A versão assinada (`SF261818250032`) tem 16 itens; a outra (`SF269882553810`) tem 18, com dois itens a mais: o inciso IV da Seção III do Anexo III (custeio e investimento das universidades e institutos federais fora da limitação de empenho) e o inciso IV do § 17 do art. 68 (ações de Defesa Civil, subfunção 182). Vale confirmar qual versão foi aprovada.
