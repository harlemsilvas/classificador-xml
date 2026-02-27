# 🔍 Classificador Inteligente de Arquivos XML

Sistema avançado para análise e classificação automática de documentos fiscais eletrônicos brasileiros.

## 🎯 Características Principais

### Análise Inteligente

- **Análise de conteúdo XML** - Não se baseia apenas no nome do arquivo
- **Identificação automática** de tipos de documentos fiscais
- **Extração de dados** relevantes (CNPJ, valores, datas)
- **Detecção de erros** em arquivos XML malformados

### Documentos Suportados

- **NFe** - Nota Fiscal Eletrônica
- **CTe** - Conhecimento de Transporte Eletrônico
- **MDFe** - Manifesto de Documentos Fiscais Eletrônicos
- **NFCe** - Nota Fiscal de Consumidor Eletrônica
- **Eventos NFe** - Cancelamento, CCe, etc.
- **Inutilização NFe** - Inutilização de numeração

### Interface Gráfica Completa

- **Seleção de pastas** intuitiva
- **Análise em tempo real** com barra de progresso
- **Múltiplas abas** para diferentes visualizações
- **Relatórios detalhados** em 3 formatos

## 🚀 Como Usar

### 1. Executar o Aplicativo

```bash
python classificador_xml_inteligente.py
```

### 2. Selecionar Pasta

- Clique em "Selecionar" para escolher a pasta com arquivos XML
- O sistema suporta pastas com milhares de arquivos

### 3. Analisar Arquivos

- Clique em "Analisar Arquivos"
- Acompanhe o progresso pela barra de progresso
- A análise é feita em thread separada (não trava a interface)

### 4. Visualizar Resultados

#### Aba "Resultados da Análise"

- Relatório completo em texto
- Estatísticas gerais
- Lista de arquivos com problemas

#### Aba "Estatísticas por Tipo"

- Quantidade de cada tipo de documento
- Percentuais relativos
- Descrição dos tipos encontrados

#### Aba "Dados Extraídos"

- Tabela detalhada com todos os arquivos
- CNPJs emitentes e destinatários
- Valores e datas extraídos
- Status de processamento

### 5. Gerar Relatórios

#### Relatório TXT

- Formato texto simples
- Ideal para visualização rápida
- Inclui estatísticas e resumos

#### Relatório CSV

- Formato planilha (Excel/LibreOffice)
- Separado por ponto-e-vírgula
- Ideal para análises em planilhas

#### Relatório JSON

- Formato estruturado
- Inclui metadados da análise
- Ideal para integração com outros sistemas

## 📊 Tipos de Análise

### Identificação de Documentos

O sistema identifica documentos através de:

- **Tags XML raiz** (nfeProc, cteProc, etc.)
- **Namespaces** oficiais do Portal Fiscal
- **Elementos filhos** característicos

### Extração de Dados

Para cada documento, extrai:

- **CNPJ do emitente**
- **CNPJ do destinatário** (quando aplicável)
- **Valores monetários** (vNF, vTPrest, etc.)
- **Datas de emissão** (dhEmi, dhEvento)
- **Informações específicas** do tipo de documento

### Tratamento de Erros

- **Arquivos XML malformados** - Identificados e reportados
- **Documentos não reconhecidos** - Classificados como "Desconhecido"
- **Erros de parsing** - Detalhados no status

## 🔧 Requisitos Técnicos

### Python 3.x com bibliotecas:

- `tkinter` - Interface gráfica (nativa)
- `xml.etree.ElementTree` - Processamento XML (nativa)
- `threading` - Processamento assíncrono (nativa)
- `csv`, `json` - Geração de relatórios (nativas)
- `pathlib`, `os` - Manipulação de arquivos (nativas)

### Sistema Operacional:

- **Windows** 10/11 (testado)
- **Linux** (compatível)
- **macOS** (compatível)

## 📁 Estrutura de Arquivos

### Entrada

```
pasta_xml/
├── nfe_documento1.xml
├── cte_transporte2.xml
├── evento_cancelamento3.xml
├── mdfe_manifesto4.xml
└── ... (outros XMLs)
```

### Saída (Relatórios)

```
relatorios/
├── classificacao_YYYYMMDD_HHMMSS.txt
├── dados_detalhados_YYYYMMDD_HHMMSS.csv
└── analise_completa_YYYYMMDD_HHMMSS.json
```

## 🎯 Casos de Uso

### Para Contadores

- Classificar lotes de NFes recebidas
- Identificar tipos de documentos por cliente
- Gerar relatórios para análise fiscal

### Para Desenvolvedores

- Analisar estrutura de XMLs fiscais
- Validar integridade de documentos
- Extrair dados para integração

### Para Empresas

- Organizar arquivo digital fiscal
- Controlar tipos de documentos emitidos
- Auditoria de documentos eletrônicos

## 🔍 Exemplos de Saída

### Relatório de Estatísticas

```
ESTATÍSTICAS POR TIPO DE DOCUMENTO:
NFe                  |   245 arquivos ( 78.5%) | Nota Fiscal Eletrônica
EventoNFe           |    45 arquivos ( 14.4%) | Evento de Nota Fiscal Eletrônica
CTe                 |    18 arquivos (  5.8%) | Conhecimento de Transporte Eletrônico
Desconhecido        |     4 arquivos (  1.3%) | Tipo não identificado
```

### Dados Extraídos (CSV)

```
arquivo;tipo;cnpj_emitente;cnpj_destinatário;valor;data_emissao;status
nfe001.xml;NFe;12345678000123;98765432000187;R$ 1250.50;2025-10-01T14:30:00;Analisado
cte002.xml;CTe;11223344000155;55667788000199;R$ 350.00;2025-10-01T16:45:00;Analisado
```

## ⚠️ Observações Importantes

### Performance

- **Análise assíncrona** - Interface não trava durante processamento
- **Memória otimizada** - Processa arquivos grandes sem problemas
- **Progress tracking** - Acompanhamento em tempo real

### Compatibilidade XML

- **Múltiplos namespaces** - Suporta diferentes versões de schemas
- **Encodings diversos** - UTF-8, ISO-8859-1, etc.
- **Documentos aninhados** - Processa estruturas complexas

### Limitações

- Focado em documentos fiscais brasileiros
- Requer estrutura XML válida mínima
- Não processa arquivos binários ou corrompidos

## 📞 Suporte

Para dúvidas ou problemas:

1. Verifique se os arquivos XML estão bem formados
2. Confirme se são documentos fiscais brasileiros válidos
3. Consulte os logs de erro na aba "Resultados da Análise"

---

**Desenvolvido para automatizar a classificação de documentos fiscais eletrônicos brasileiros.**
