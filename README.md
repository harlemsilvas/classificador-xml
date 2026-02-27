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

## 📁 Arquivos do Módulo

### Aplicativo Principal

- **`classificador_xml_inteligente.py`** - Interface gráfica completa com análise avançada

### Utilitários e Demos

- **`exemplo_classificador.py`** - Cria XMLs de exemplo e demonstra uso
- **`classifica-tipo-arquivo.py`** - Script simples de classificação (versão básica)

### Dados de Teste

- **`exemplos_xml/`** - Pasta com 9 arquivos XML de exemplo para teste

## 🚀 Como Usar

### 1. Executar o Aplicativo Principal

```bash
cd apps/classificador-xml
python classificador_xml_inteligente.py
```

### 2. Criar Exemplos de Teste (Opcional)

```bash
python exemplo_classificador.py
```

### 3. Usar o Classificador

1. Clique em "Selecionar" para escolher a pasta com arquivos XML
2. Clique em "Analisar Arquivos"
3. Acompanhe o progresso pela barra de progresso
4. Visualize resultados nas 3 abas especializadas

### 4. Gerar Relatórios

- **TXT**: Relatório texto completo
- **CSV**: Para análise em planilhas (Excel/LibreOffice)
- **JSON**: Para integração com sistemas

## 📊 Interface e Abas

### Aba "Resultados da Análise"

- Relatório completo em texto
- Estatísticas gerais
- Lista de arquivos com problemas

### Aba "Estatísticas por Tipo"

- Quantidade de cada tipo de documento
- Percentuais relativos
- Descrição dos tipos encontrados

### Aba "Dados Extraídos"

- Tabela detalhada com todos os arquivos
- CNPJs emitentes e destinatários
- Valores e datas extraídos
- Status de processamento

## 🔧 Análise Avançada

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

## 📈 Exemplos de Saída

### Estatísticas Típicas:

```
ESTATÍSTICAS POR TIPO DE DOCUMENTO:
NFe                  |   245 arquivos ( 78.5%) | Nota Fiscal Eletrônica
EventoNFe           |    45 arquivos ( 14.4%) | Evento de Nota Fiscal Eletrônica
CTe                 |    18 arquivos (  5.8%) | Conhecimento de Transporte Eletrônico
Desconhecido        |     4 arquivos (  1.3%) | Tipo não identificado
```

### Dados Extraídos (CSV):

```
arquivo;tipo;cnpj_emitente;cnpj_destinatário;valor;data_emissao;status
nfe001.xml;NFe;12345678000123;98765432000187;R$ 1250.50;2025-10-01T14:30:00;Analisado
cte002.xml;CTe;11223344000155;55667788000199;R$ 350.00;2025-10-01T16:45:00;Analisado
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

## 🔧 Requisitos Técnicos

### Python 3.x com bibliotecas nativas:

- `tkinter` - Interface gráfica
- `xml.etree.ElementTree` - Processamento XML
- `threading` - Processamento assíncrono
- `csv`, `json` - Geração de relatórios
- `pathlib`, `os` - Manipulação de arquivos

### Sistema Operacional:

- **Windows** 10/11 (testado)
- **Linux** (compatível)
- **macOS** (compatível)

## ⚡ Performance

### Características

- **Análise assíncrona** - Interface não trava durante processamento
- **Memória otimizada** - Processa arquivos grandes sem problemas
- **Progress tracking** - Acompanhamento em tempo real
- **Suporte a milhares** de arquivos

### Compatibilidade XML

- **Múltiplos namespaces** - Suporta diferentes versões de schemas
- **Encodings diversos** - UTF-8, ISO-8859-1, etc.
- **Documentos aninhados** - Processa estruturas complexas

## 📞 Suporte

Para dúvidas:

1. Execute o script `exemplo_classificador.py` para ver demonstração
2. Use a pasta `exemplos_xml/` para testes
3. Execute os testes na pasta `../../testes/`
4. Verifique logs de erro na aba "Resultados da Análise"

---

**Sistema inteligente de classificação e análise de documentos fiscais eletrônicos brasileiros**
