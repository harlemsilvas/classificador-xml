"""
Script de Exemplo/Teste para o Classificador XML
Demonstra o uso das funcionalidades principais sem interface gráfica
"""

import os
import xml.etree.ElementTree as ET
from datetime import datetime
from collections import defaultdict


def criar_xml_exemplo(nome_arquivo, tipo_documento='NFe'):
    """Cria arquivos XML de exemplo para teste"""
    
    templates = {
        'NFe': '''<?xml version="1.0" encoding="UTF-8"?>
<nfeProc xmlns="http://www.portalfiscal.inf.br/nfe">
    <NFe>
        <infNFe>
            <emit>
                <CNPJ>12345678000123</CNPJ>
                <xNome>Empresa Emitente LTDA</xNome>
            </emit>
            <dest>
                <CNPJ>98765432000187</CNPJ>
                <xNome>Empresa Destinatária LTDA</xNome>
            </dest>
            <total>
                <ICMSTot>
                    <vNF>1250.50</vNF>
                </ICMSTot>
            </total>
            <ide>
                <dhEmi>2025-10-06T14:30:00-03:00</dhEmi>
                <nNF>000001234</nNF>
            </ide>
        </infNFe>
    </NFe>
</nfeProc>''',
        
        'CTe': '''<?xml version="1.0" encoding="UTF-8"?>
<cteProc xmlns="http://www.portalfiscal.inf.br/cte">
    <CTe>
        <infCte>
            <emit>
                <CNPJ>11223344000155</CNPJ>
                <xNome>Transportadora ABC LTDA</xNome>
            </emit>
            <rem>
                <CNPJ>55667788000199</CNPJ>
                <xNome>Remetente XYZ LTDA</xNome>
            </rem>
            <vPrest>
                <vTPrest>350.00</vTPrest>
            </vPrest>
            <ide>
                <dhEmi>2025-10-06T16:45:00-03:00</dhEmi>
                <nCT>000000567</nCT>
            </ide>
        </infCte>
    </CTe>
</cteProc>''',
        
        'EventoNFe': '''<?xml version="1.0" encoding="UTF-8"?>
<procEventoNFe xmlns="http://www.portalfiscal.inf.br/nfe">
    <evento>
        <infEvento>
            <chNFe>12345678000123550010000012341234567890</chNFe>
            <dhEvento>2025-10-06T18:00:00-03:00</dhEvento>
            <tpEvento>110111</tpEvento>
            <xEvento>Cancelamento</xEvento>
        </infEvento>
    </evento>
</procEventoNFe>''',
        
        'InutNFe': '''<?xml version="1.0" encoding="UTF-8"?>
<procInutNFe xmlns="http://www.portalfiscal.inf.br/nfe">
    <inutNFe>
        <infInut>
            <CNPJ>12345678000123</CNPJ>
            <ano>25</ano>
            <serie>001</serie>
            <nNFIni>000001000</nNFIni>
            <nNFFin>000001010</nNFFin>
            <xJust>Erro na sequência de numeração</xJust>
        </infInut>
    </inutNFe>
</procInutNFe>'''
    }
    
    conteudo = templates.get(tipo_documento, templates['NFe'])
    
    with open(nome_arquivo, 'w', encoding='utf-8') as f:
        f.write(conteudo)
    
    print(f"Arquivo {nome_arquivo} criado ({tipo_documento})")


def criar_arquivos_exemplo():
    """Cria uma pasta com arquivos XML de exemplo"""
    pasta_exemplo = "exemplos_xml"
    
    if not os.path.exists(pasta_exemplo):
        os.makedirs(pasta_exemplo)
        print(f"Pasta {pasta_exemplo} criada")
    
    # Criar diferentes tipos de documentos
    exemplos = [
        ('nfe_venda_001.xml', 'NFe'),
        ('nfe_venda_002.xml', 'NFe'),
        ('nfe_venda_003.xml', 'NFe'),
        ('cte_transporte_001.xml', 'CTe'),
        ('cte_transporte_002.xml', 'CTe'),
        ('evento_cancelamento_001.xml', 'EventoNFe'),
        ('evento_carta_correcao_001.xml', 'EventoNFe'),
        ('inutilizacao_001.xml', 'InutNFe'),
    ]
    
    for nome_arquivo, tipo_doc in exemplos:
        caminho_completo = os.path.join(pasta_exemplo, nome_arquivo)
        criar_xml_exemplo(caminho_completo, tipo_doc)
    
    # Criar um arquivo XML malformado para teste
    arquivo_erro = os.path.join(pasta_exemplo, 'arquivo_com_erro.xml')
    with open(arquivo_erro, 'w', encoding='utf-8') as f:
        f.write('<?xml version="1.0"?><xml_malformado><tag_nao_fechada>')
    print(f"Arquivo {arquivo_erro} criado (com erro para teste)")
    
    print(f"\n✅ {len(exemplos) + 1} arquivos de exemplo criados na pasta '{pasta_exemplo}'")
    return pasta_exemplo


def analisar_pasta_exemplo(pasta):
    """Análise simples da pasta de exemplo (versão linha de comando)"""
    print(f"\n🔍 Analisando pasta: {pasta}")
    print("=" * 60)
    
    tipos_documentos = {
        'nfeProc': 'Nota Fiscal Eletrônica',
        'cteProc': 'Conhecimento de Transporte Eletrônico',
        'procEventoNFe': 'Evento de Nota Fiscal Eletrônica',
        'procInutNFe': 'Inutilização de Numeração NFe'
    }
    
    estatisticas = defaultdict(int)
    arquivos_analisados = []
    
    for arquivo in os.listdir(pasta):
        if arquivo.lower().endswith('.xml'):
            caminho_arquivo = os.path.join(pasta, arquivo)
            
            try:
                tree = ET.parse(caminho_arquivo)
                root = tree.getroot()
                
                # Identificar tipo pela tag raiz
                root_tag = root.tag.split('}')[-1] if '}' in root.tag else root.tag
                tipo_identificado = root_tag if root_tag in tipos_documentos else 'Desconhecido'
                
                # Extrair CNPJ do emitente (busca simples)
                cnpj_emitente = ''
                for elem in root.iter():
                    if elem.tag.endswith('CNPJ') and elem.text and len(elem.text) == 14:
                        cnpj_emitente = elem.text
                        break
                
                estatisticas[tipo_identificado] += 1
                arquivos_analisados.append({
                    'arquivo': arquivo,
                    'tipo': tipo_identificado,
                    'cnpj': cnpj_emitente,
                    'status': 'OK'
                })
                
            except ET.ParseError as e:
                estatisticas['Erro XML'] += 1
                arquivos_analisados.append({
                    'arquivo': arquivo,
                    'tipo': 'Erro',
                    'cnpj': '',
                    'status': f'Erro XML: {str(e)[:50]}...'
                })
            except Exception as e:
                estatisticas['Erro'] += 1
                arquivos_analisados.append({
                    'arquivo': arquivo,
                    'tipo': 'Erro',
                    'cnpj': '',
                    'status': f'Erro: {str(e)[:50]}...'
                })
    
    # Exibir estatísticas
    print("ESTATÍSTICAS:")
    print("-" * 30)
    total_arquivos = sum(estatisticas.values())
    
    for tipo, quantidade in sorted(estatisticas.items()):
        percentual = (quantidade / total_arquivos * 100) if total_arquivos > 0 else 0
        descricao = tipos_documentos.get(tipo, 'Tipo não identificado')
        print(f"{tipo:20} | {quantidade:3} arquivos ({percentual:5.1f}%) | {descricao}")
    
    print(f"\nTotal de arquivos: {total_arquivos}")
    
    # Exibir detalhes
    print("\nDETALHES DOS ARQUIVOS:")
    print("-" * 50)
    print(f"{'Arquivo':<25} | {'Tipo':<15} | {'CNPJ':<15} | Status")
    print("-" * 50)
    
    for arquivo in arquivos_analisados:
        print(f"{arquivo['arquivo']:<25} | {arquivo['tipo']:<15} | {arquivo['cnpj']:<15} | {arquivo['status']}")
    
    return arquivos_analisados


def demonstrar_uso():
    """Demonstra o uso completo do sistema"""
    print("🚀 DEMONSTRAÇÃO DO CLASSIFICADOR XML")
    print("=" * 60)
    
    # Criar arquivos de exemplo
    pasta_exemplo = criar_arquivos_exemplo()
    
    # Analisar os arquivos
    arquivos_analisados = analisar_pasta_exemplo(pasta_exemplo)
    
    # Mostrar instruções para usar a versão com GUI
    print("\n" + "=" * 60)
    print("📋 PRÓXIMOS PASSOS:")
    print("=" * 60)
    print("1. Execute o classificador com interface gráfica:")
    print("   python classificador_xml_inteligente.py")
    print("")
    print("2. Selecione a pasta 'exemplos_xml' criada")
    print("")
    print("3. Clique em 'Analisar Arquivos' para ver a análise completa")
    print("")
    print("4. Gere relatórios em TXT, CSV ou JSON")
    print("")
    print("5. Para usar seus próprios arquivos XML:")
    print("   - Substitua o conteúdo da pasta 'exemplos_xml'")
    print("   - Ou selecione outra pasta no aplicativo")
    
    return pasta_exemplo


if __name__ == "__main__":
    demonstrar_uso()