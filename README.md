# FCUP-EPIDEMIOLOGY

[![University](<https://img.shields.io/badge/Universidade-U.Porto%20%7C%20FCUP%20%E2%80%A2%20ICBAS-005A9C?style=flat-square>)](https://www.up.pt/fcup/pt/)
[![Course](<https://img.shields.io/badge/Licenciatura-Bioinform%C3%A1tica%20(3.%C2%BA%20Ano)-blue?style=flat-square>)](https://sigarra.up.pt/fcup/pt/cur_geral.cur_view?pv_ano_lectivo=2026&pv_origem=CUR&pv_tipo_cur_sigla=L&pv_curso_id=29881)
[![Subject](<https://img.shields.io/badge/UC-Epidemiologia%202026%2F2027-success?style=flat-square>)](https://sigarra.up.pt/icbas/pt/ucurr_geral.ficha_uc_view?pv_ocorrencia_id=594820)
[![GitHub Pages](<https://img.shields.io/badge/Web-GitHub%20Pages-informational?style=flat-square>)](https://amarcos20.github.io/FCUP-EPIDEMIOLOGY/)

> **Consumo Habitual de Cafeína e o Risco de Doença de Parkinson: Protocolo de um Estudo Caso-Controlo Multicêntrico em Unidades Locais de Saúde de Portugal Continental**

Trabalho final desenvolvido no âmbito da Unidade Curricular de **Epidemiologia** da Licenciatura em **Bioinformática** (FCUP / ICBAS, Universidade do Porto, ano letivo 2026/2027).

**Versão Web Interativa:** [https://amarcos20.github.io/FCUP-EPIDEMIOLOGY/](https://amarcos20.github.io/FCUP-EPIDEMIOLOGY/)
*(O site mostra exatamente os PDFs de `documentos/`.)*

---

## 1. Destaques do Protocolo

* **Desenho de Estudo:** Observacional, caso-controlo multicêntrico, emparelhado 1:3 por sexo e idade (±3 anos).
* **População:** Adultos dos 50 aos 80 anos acompanhados em 12 Unidades Locais de Saúde (ULS) selecionadas de Portugal continental (~43% da população do continente).
* **Exposição:** Consumo habitual de cafeína (expresso, galão ou meia de leite, filtro, instantâneo, descafeinado, chá, refrigerantes de cola e bebidas energéticas) no ano situado 5 anos antes dos sintomas motores.
* **Tamanho Amostral:** 827 casos e 2.481 controlos (3.308 participantes) calculados pelo método de Dupont (1988) para estudos emparelhados ($M = 3$; $\alpha = 0{,}05$; poder $= 80\%$; $\text{OR} = 0{,}75$; $p_0 = 80\%$; $\Phi = 0{,}20$).
* **Duração Estimada:** ~3 anos de recrutamento (≈ 300 casos/ano nas 12 ULS) e ~4,5 anos de duração total do estudo.
* **Análise Estatística:** Regressão logística condicional multivariada com ajuste para fatores de confusão (tabagismo, álcool, atividade física, terapêutica hormonal de substituição, história familiar, pesticidas, traumatismos cranianos, condições sociodemográficas/socioeconómicas e profissão), relação dose-resposta e análise exploratória de modificação de efeito.

---

## 2. Estrutura do Repositório

| Ficheiro / Pasta | Descrição |
| --- | --- |
| [`documentos/Protocolo_Cafeina_Parkinson.pdf`](documentos/Protocolo_Cafeina_Parkinson.pdf) | Protocolo de investigação epidemiológica e apêndice metodológico (versão final em PDF) |
| [`documentos/Protocolo_Cafeina_Parkinson.docx`](documentos/Protocolo_Cafeina_Parkinson.docx) | Versão editável do protocolo (DOCX) |
| [`documentos/Apresentacao_Cafeina_Parkinson.pdf`](documentos/Apresentacao_Cafeina_Parkinson.pdf) | Diapositivos da apresentação oral (PDF) |
| [`artigos/`](artigos/) | Artigos científicos, meta-análises e relatórios oficiais usados como referência |
| `index.html`, `apresentacao/`, `documento/`, `downloads/` | Site do GitHub Pages, gerado a partir dos PDFs: é igual aos PDFs |
| [`versao-html-antiga/`](versao-html-antiga/) | Versão anterior do protocolo em HTML (texto), arquivada |
| [`scripts/build_pages.py`](scripts/build_pages.py) | Gera o site a partir dos PDFs |

Para atualizar o site depois de alterar um PDF (requer `pdftoppm` e `pdfinfo`):

```bash
python scripts/build_pages.py --out . --title "Cafeína e Doença de Parkinson: protocolo de estudo caso-controlo" \
  --slides documentos/Apresentacao_Cafeina_Parkinson.pdf --slides-title "Apresentação" \
  --doc documentos/Protocolo_Cafeina_Parkinson.pdf --doc-title "Protocolo" \
  --download documentos/Protocolo_Cafeina_Parkinson.pdf --download documentos/Apresentacao_Cafeina_Parkinson.pdf --download documentos/Protocolo_Cafeina_Parkinson.docx
```

---

## 3. Autores

| Estudante                                     |  Número  |                                                                      GitHub                                                                      |                                                                                LinkedIn                                                                                |
| --------------------------------------------- | :-------: | :----------------------------------------------------------------------------------------------------------------------------------------------: | :--------------------------------------------------------------------------------------------------------------------------------------------------------------------: |
| **Afonso Gomes dos Santos**             | 202406167 | [![GitHub](https://img.shields.io/badge/afonsogsdantos-100000?style=flat-square&logo=github&logoColor=white)](https://github.com/afonsogsdantos/) | [![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/afonso-gomes-santos-5982b2411/) |
| **Afonso Miguel Vieira Marcos**         | 202404088 |      [![GitHub](https://img.shields.io/badge/amarcos20-100000?style=flat-square&logo=github&logoColor=white)](https://github.com/amarcos20)      |        [![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/afonsomarcos20/)        |
| **Artur Miguel Guerreiro Anselmo**      | 202403965 |   [![GitHub](https://img.shields.io/badge/arturanselmo-100000?style=flat-square&logo=github&logoColor=white)](https://github.com/arturanselmo)   |    [![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/artur-anselmo-3936b2242/)    |
| **Pedro Miguel Moreira Pereira Afonso** | 202404125 |       [![GitHub](https://img.shields.io/badge/PedroA35-100000?style=flat-square&logo=github&logoColor=white)](https://github.com/PedroA35)       |    [![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=flat-square&logo=linkedin&logoColor=white)](https://www.linkedin.com/in/pedro-afonso-282a43294/)    |
| **Rafael Raposo dos Santos**            | 202405265 | [![GitHub](https://img.shields.io/badge/Rafael00Santos-100000?style=flat-square&logo=github&logoColor=white)](https://github.com/Rafael00Santos/) |                  [![LinkedIn](https://img.shields.io/badge/LinkedIn-0077B5?style=flat-square&logo=linkedin&logoColor=white)](https://linkedin.com/in/)                  |

---

## 4. Docentes

* **Prof.ª Doutora Maria José Afonso Teodósio Bento**
* **Prof.ª Doutora Marina Barroso Pereira Pinheiro**
* **Prof.ª Doutora Ana Sofia de Almeida Aguiar**

---

*Faculdade de Ciências da Universidade do Porto (FCUP) · Instituto de Ciências Biomédicas Abel Salazar (ICBAS)*
*2026/2027*
