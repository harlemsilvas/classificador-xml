"""
Classificador Inteligente de Arquivos XML
Sistema avançado para análise e classificação de documentos fiscais eletrônicos

Características:
- Análise do conteúdo XML (não apenas nome do arquivo)
- Interface gráfica intuitiva
- Relatórios detalhados
- Suporte a múltiplos tipos de documentos fiscais
- Extração automática de dados relevantes
"""

import tkinter as tk
from tkinter import ttk, filedialog, messagebox, scrolledtext
import xml.etree.ElementTree as ET
import os
import re
import json
import csv
from pathlib import Path
from datetime import datetime
from collections import defaultdict
import threading


class ClassificadorXML:
    def __init__(self, root):
        self.root = root
        self.root.title("Classificador Inteligente de Arquivos XML")
        self.root.geometry("1200x800")
        
        # Variáveis
        self.pasta_selecionada = tk.StringVar()
        self.arquivos_analisados = []
        self.estatisticas = defaultdict(int)
        self.dados_extraidos = []
        
        # Tipos de documentos fiscais conhecidos
        self.tipos_documentos = {
            'NFe': {
                'root_tags': ['nfeProc', 'NFe'],
                'namespaces': ['http://www.portalfiscal.inf.br/nfe'],
                'campos_chave': ['emit/CNPJ', 'dest/CNPJ', 'vNF', 'dhEmi'],
                'descricao': 'Nota Fiscal Eletrônica'
            },
            'CTe': {
                'root_tags': ['cteProc', 'CTe'],
                'namespaces': ['http://www.portalfiscal.inf.br/cte'],
                'campos_chave': ['emit/CNPJ', 'rem/CNPJ', 'vTPrest', 'dhEmi'],
                'descricao': 'Conhecimento de Transporte Eletrônico'
            },
            'MDFe': {
                'root_tags': ['mdfeProc', 'MDFe'],
                'namespaces': ['http://www.portalfiscal.inf.br/mdfe'],
                'campos_chave': ['emit/CNPJ', 'dhEmi'],
                'descricao': 'Manifesto de Documentos Fiscais Eletrônicos'
            },
            'EventoNFe': {
                'root_tags': ['procEventoNFe', 'evento'],
                'namespaces': ['http://www.portalfiscal.inf.br/nfe'],
                'campos_chave': ['chNFe', 'tpEvento', 'dhEvento'],
                'descricao': 'Evento de Nota Fiscal Eletrônica'
            },
            'InutNFe': {
                'root_tags': ['procInutNFe', 'inutNFe'],
                'namespaces': ['http://www.portalfiscal.inf.br/nfe'],
                'campos_chave': ['CNPJ', 'ano', 'serie', 'nNFIni', 'nNFFin'],
                'descricao': 'Inutilização de Numeração NFe'
            },
            'NFCe': {
                'root_tags': ['nfceProc', 'NFCe'],
                'namespaces': ['http://www.portalfiscal.inf.br/nfe'],
                'campos_chave': ['emit/CNPJ', 'vNF', 'dhEmi'],
                'descricao': 'Nota Fiscal de Consumidor Eletrônica'
            }
        }
        
        self.criar_interface()
        
    def criar_interface(self):
        """Cria a interface gráfica principal"""
        # Frame principal
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configurar grid
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(1, weight=1)
        main_frame.rowconfigure(4, weight=1)
        
        # Título
        titulo = ttk.Label(main_frame, text="Classificador Inteligente de Arquivos XML", 
                          font=('Arial', 16, 'bold'))
        titulo.grid(row=0, column=0, columnspan=3, pady=(0, 20))
        
        # Seleção de pasta
        ttk.Label(main_frame, text="Pasta com arquivos XML:").grid(row=1, column=0, sticky='w', pady=5)
        ttk.Entry(main_frame, textvariable=self.pasta_selecionada, width=60).grid(row=1, column=1, sticky='ew', padx=5)
        ttk.Button(main_frame, text="Selecionar", command=self.selecionar_pasta).grid(row=1, column=2, padx=5)
        
        # Botões de ação
        frame_botoes = ttk.Frame(main_frame)
        frame_botoes.grid(row=2, column=0, columnspan=3, pady=20)
        
        ttk.Button(frame_botoes, text="Analisar Arquivos", command=self.analisar_arquivos).pack(side='left', padx=5)
        ttk.Button(frame_botoes, text="Gerar Relatório TXT", command=self.gerar_relatorio_txt).pack(side='left', padx=5)
        ttk.Button(frame_botoes, text="Gerar Relatório CSV", command=self.gerar_relatorio_csv).pack(side='left', padx=5)
        ttk.Button(frame_botoes, text="Gerar Relatório JSON", command=self.gerar_relatorio_json).pack(side='left', padx=5)
        ttk.Button(frame_botoes, text="Limpar", command=self.limpar_resultados).pack(side='left', padx=5)
        
        # Barra de progresso
        self.progress = ttk.Progressbar(main_frame, mode='determinate')
        self.progress.grid(row=3, column=0, columnspan=3, sticky='ew', pady=10)
        
        # Notebook para abas
        self.notebook = ttk.Notebook(main_frame)
        self.notebook.grid(row=4, column=0, columnspan=3, sticky='nsew', pady=5)
        
        # Aba de Resultados
        self.frame_resultados = ttk.Frame(self.notebook)
        self.notebook.add(self.frame_resultados, text="Resultados da Análise")
        
        # Aba de Estatísticas
        self.frame_estatisticas = ttk.Frame(self.notebook)
        self.notebook.add(self.frame_estatisticas, text="Estatísticas por Tipo")
        
        # Aba de Dados Detalhados
        self.frame_detalhes = ttk.Frame(self.notebook)
        self.notebook.add(self.frame_detalhes, text="Dados Extraídos")
        
        self.criar_aba_resultados()
        self.criar_aba_estatisticas()
        self.criar_aba_detalhes()
        
        # Status bar
        self.status_var = tk.StringVar(value="Pronto para análise")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief='sunken')
        status_bar.grid(row=5, column=0, columnspan=3, sticky='ew', pady=(10, 0))
        
    def criar_aba_resultados(self):
        """Cria a aba de resultados principais"""
        # Text widget para resultados
        self.text_resultados = scrolledtext.ScrolledText(self.frame_resultados, 
                                                        wrap=tk.WORD, 
                                                        height=20, 
                                                        font=('Consolas', 10))
        self.text_resultados.pack(fill='both', expand=True, padx=10, pady=10)
        
    def criar_aba_estatisticas(self):
        """Cria a aba de estatísticas"""
        # Treeview para estatísticas
        colunas = ('Tipo', 'Quantidade', 'Percentual', 'Descrição')
        self.tree_stats = ttk.Treeview(self.frame_estatisticas, columns=colunas, show='headings')
        
        for col in colunas:
            self.tree_stats.heading(col, text=col)
            self.tree_stats.column(col, width=150, anchor='center')
            
        # Scrollbar para o treeview
        scrollbar_stats = ttk.Scrollbar(self.frame_estatisticas, orient='vertical', command=self.tree_stats.yview)
        self.tree_stats.configure(yscrollcommand=scrollbar_stats.set)
        
        self.tree_stats.pack(side='left', fill='both', expand=True, padx=10, pady=10)
        scrollbar_stats.pack(side='right', fill='y', pady=10)
        
    def criar_aba_detalhes(self):
        """Cria a aba de dados detalhados extraídos"""
        # Treeview para dados detalhados
        colunas_det = ('Arquivo', 'Tipo', 'CNPJ Emitente', 'CNPJ Destinatário', 'Valor', 'Data/Hora', 'Status')
        self.tree_detalhes = ttk.Treeview(self.frame_detalhes, columns=colunas_det, show='headings')
        
        for col in colunas_det:
            self.tree_detalhes.heading(col, text=col)
            if col == 'Arquivo':
                self.tree_detalhes.column(col, width=200)
            else:
                self.tree_detalhes.column(col, width=120, anchor='center')
                
        # Scrollbar para detalhes
        scrollbar_det = ttk.Scrollbar(self.frame_detalhes, orient='vertical', command=self.tree_detalhes.yview)
        self.tree_detalhes.configure(yscrollcommand=scrollbar_det.set)
        
        self.tree_detalhes.pack(side='left', fill='both', expand=True, padx=10, pady=10)
        scrollbar_det.pack(side='right', fill='y', pady=10)
        
    def selecionar_pasta(self):
        """Seleciona a pasta com arquivos XML"""
        pasta = filedialog.askdirectory(title="Selecione a pasta com arquivos XML")
        if pasta:
            self.pasta_selecionada.set(pasta)
            self.status_var.set(f"Pasta selecionada: {pasta}")
            
    def analisar_arquivos(self):
        """Executa a análise dos arquivos XML em thread separada"""
        if not self.pasta_selecionada.get():
            messagebox.showerror("Erro", "Selecione uma pasta primeiro!")
            return
            
        # Executar em thread para não travar a interface
        thread = threading.Thread(target=self._analisar_arquivos_thread)
        thread.daemon = True
        thread.start()
        
    def _analisar_arquivos_thread(self):
        """Thread para análise dos arquivos"""
        try:
            pasta = self.pasta_selecionada.get()
            arquivos_xml = [f for f in os.listdir(pasta) if f.lower().endswith('.xml')]
            
            if not arquivos_xml:
                messagebox.showinfo("Aviso", "Nenhum arquivo XML encontrado na pasta selecionada!")
                return
                
            self.root.after(0, lambda: self.progress.configure(maximum=len(arquivos_xml)))
            self.root.after(0, lambda: self.status_var.set("Analisando arquivos..."))
            
            # Limpar dados anteriores
            self.arquivos_analisados = []
            self.estatisticas = defaultdict(int)
            self.dados_extraidos = []
            
            for i, arquivo in enumerate(arquivos_xml):
                caminho_arquivo = os.path.join(pasta, arquivo)
                resultado = self.analisar_xml(caminho_arquivo)
                
                if resultado:
                    self.arquivos_analisados.append(resultado)
                    self.estatisticas[resultado['tipo']] += 1
                    self.dados_extraidos.append(resultado)
                    
                # Atualizar progresso
                self.root.after(0, lambda i=i: self.progress.configure(value=i+1))
                self.root.after(0, lambda i=i, total=len(arquivos_xml): 
                               self.status_var.set(f"Processando... {i+1}/{total}"))
                
            # Atualizar interface com resultados
            self.root.after(0, self.atualizar_interface_resultados)
            self.root.after(0, lambda: self.status_var.set(f"Análise concluída! {len(self.arquivos_analisados)} arquivos processados"))
            
        except Exception as e:
            self.root.after(0, lambda: messagebox.showerror("Erro", f"Erro durante análise: {str(e)}"))
            self.root.after(0, lambda: self.status_var.set("Erro na análise"))
            
    def analisar_xml(self, caminho_arquivo):
        """Analisa um arquivo XML individual"""
        try:
            # Informações básicas do arquivo
            info_arquivo = {
                'arquivo': os.path.basename(caminho_arquivo),
                'caminho': caminho_arquivo,
                'tamanho': os.path.getsize(caminho_arquivo),
                'modificado': datetime.fromtimestamp(os.path.getmtime(caminho_arquivo)),
                'tipo': 'Desconhecido',
                'descricao': 'Tipo não identificado',
                'cnpj_emitente': '',
                'cnpj_destinatario': '',
                'valor': '',
                'data_emissao': '',
                'status': 'Analisado',
                'detalhes': {}
            }
            
            # Tentar analisar o conteúdo XML
            try:
                tree = ET.parse(caminho_arquivo)
                root = tree.getroot()
                
                # Identificar tipo do documento
                tipo_identificado = self.identificar_tipo_documento(root)
                if tipo_identificado:
                    info_arquivo['tipo'] = tipo_identificado
                    info_arquivo['descricao'] = self.tipos_documentos[tipo_identificado]['descricao']
                    
                    # Extrair dados específicos baseado no tipo
                    dados_especificos = self.extrair_dados_especificos(root, tipo_identificado)
                    info_arquivo.update(dados_especificos)
                    
            except ET.ParseError as e:
                info_arquivo['status'] = f'Erro XML: {str(e)[:50]}...'
            except Exception as e:
                info_arquivo['status'] = f'Erro: {str(e)[:50]}...'
                
            return info_arquivo
            
        except Exception as e:
            return {
                'arquivo': os.path.basename(caminho_arquivo),
                'tipo': 'Erro',
                'status': f'Erro ao processar: {str(e)[:50]}...',
                'descricao': 'Arquivo com erro'
            }
            
    def identificar_tipo_documento(self, root):
        """Identifica o tipo de documento fiscal baseado na estrutura XML"""
        # Verificar tag raiz e namespaces
        root_tag = root.tag.split('}')[-1] if '}' in root.tag else root.tag
        namespace = root.tag.split('}')[0][1:] if '}' in root.tag else ''
        
        for tipo, config in self.tipos_documentos.items():
            # Verificar se a tag raiz coincide
            if root_tag in config['root_tags']:
                return tipo
                
            # Verificar por namespace
            if namespace and namespace in config['namespaces']:
                return tipo
                
            # Verificar por elementos filhos característicos
            for child in root:
                child_tag = child.tag.split('}')[-1] if '}' in child.tag else child.tag
                if child_tag in config['root_tags']:
                    return tipo
                    
        return None
        
    def extrair_dados_especificos(self, root, tipo_doc):
        """Extrai dados específicos baseado no tipo de documento"""
        dados = {
            'cnpj_emitente': '',
            'cnpj_destinatario': '',
            'valor': '',
            'data_emissao': '',
            'detalhes': {}
        }
        
        try:
            config = self.tipos_documentos[tipo_doc]
            
            # Namespaces para busca
            namespaces = {'': config['namespaces'][0]} if config['namespaces'] else {}
            
            # Buscar dados usando XPath
            for campo in config['campos_chave']:
                elementos = self.buscar_elemento_xml(root, campo, namespaces)
                if elementos:
                    valor = elementos[0].text if elementos[0].text else ''
                    
                    # Classificar o tipo de dado
                    if 'CNPJ' in campo and 'emit' in campo:
                        dados['cnpj_emitente'] = valor
                    elif 'CNPJ' in campo and ('dest' in campo or 'rem' in campo):
                        dados['cnpj_destinatario'] = valor
                    elif any(v in campo for v in ['vNF', 'vTPrest']):
                        dados['valor'] = f"R$ {valor}" if valor else ''
                    elif 'dhEmi' in campo or 'dhEvento' in campo:
                        dados['data_emissao'] = valor
                        
                    # Guardar detalhes adicionais
                    dados['detalhes'][campo] = valor
                    
        except Exception as e:
            dados['detalhes']['erro_extracao'] = str(e)
            
        return dados
        
    def buscar_elemento_xml(self, root, xpath, namespaces=None):
        """Busca elementos XML usando diferentes estratégias"""
        estrategias = [
            xpath,  # XPath original
            f'.//{xpath.split("/")[-1]}',  # Busca em qualquer lugar
            f'.//{{}}:{xpath}'.format(list(namespaces.values())[0]) if namespaces else xpath,  # Com namespace
        ]
        
        for estrategia in estrategias:
            try:
                elementos = root.findall(estrategia, namespaces or {})
                if elementos:
                    return elementos
            except:
                continue
                
        return []
        
    def atualizar_interface_resultados(self):
        """Atualiza a interface com os resultados da análise"""
        # Atualizar aba de resultados
        self.text_resultados.delete(1.0, tk.END)
        
        relatorio = self.gerar_relatorio_texto()
        self.text_resultados.insert(1.0, relatorio)
        
        # Atualizar aba de estatísticas
        for item in self.tree_stats.get_children():
            self.tree_stats.delete(item)
            
        total_arquivos = len(self.arquivos_analisados)
        for tipo, quantidade in self.estatisticas.items():
            percentual = (quantidade / total_arquivos * 100) if total_arquivos > 0 else 0
            descricao = self.tipos_documentos.get(tipo, {}).get('descricao', 'Tipo desconhecido')
            
            self.tree_stats.insert('', 'end', values=(
                tipo, quantidade, f"{percentual:.1f}%", descricao
            ))
            
        # Atualizar aba de detalhes
        for item in self.tree_detalhes.get_children():
            self.tree_detalhes.delete(item)
            
        for arquivo in self.dados_extraidos:
            self.tree_detalhes.insert('', 'end', values=(
                arquivo.get('arquivo', ''),
                arquivo.get('tipo', ''),
                arquivo.get('cnpj_emitente', ''),
                arquivo.get('cnpj_destinatario', ''),
                arquivo.get('valor', ''),
                arquivo.get('data_emissao', ''),
                arquivo.get('status', '')
            ))
            
    def gerar_relatorio_texto(self):
        """Gera relatório em formato texto"""
        linhas = []
        linhas.append("=" * 80)
        linhas.append("RELATÓRIO DE CLASSIFICAÇÃO DE ARQUIVOS XML")
        linhas.append("=" * 80)
        linhas.append(f"Data da análise: {datetime.now().strftime('%d/%m/%Y %H:%M:%S')}")
        linhas.append(f"Pasta analisada: {self.pasta_selecionada.get()}")
        linhas.append(f"Total de arquivos processados: {len(self.arquivos_analisados)}")
        linhas.append("")
        
        # Estatísticas por tipo
        linhas.append("ESTATÍSTICAS POR TIPO DE DOCUMENTO:")
        linhas.append("-" * 50)
        for tipo, quantidade in sorted(self.estatisticas.items()):
            percentual = (quantidade / len(self.arquivos_analisados) * 100) if self.arquivos_analisados else 0
            descricao = self.tipos_documentos.get(tipo, {}).get('descricao', 'Tipo desconhecido')
            linhas.append(f"{tipo:20} | {quantidade:5} arquivos ({percentual:5.1f}%) | {descricao}")
            
        linhas.append("")
        
        # Resumo por CNPJ (se houver)
        cnpjs = defaultdict(int)
        for arquivo in self.dados_extraidos:
            cnpj = arquivo.get('cnpj_emitente', '').strip()
            if cnpj:
                cnpjs[cnpj] += 1
                
        if cnpjs:
            linhas.append("RESUMO POR CNPJ EMITENTE:")
            linhas.append("-" * 30)
            for cnpj, quantidade in sorted(cnpjs.items(), key=lambda x: x[1], reverse=True):
                linhas.append(f"{cnpj}: {quantidade} arquivos")
            linhas.append("")
            
        # Lista detalhada de arquivos com problemas
        problemas = [a for a in self.arquivos_analisados if 'Erro' in a.get('status', '')]
        if problemas:
            linhas.append("ARQUIVOS COM PROBLEMAS:")
            linhas.append("-" * 30)
            for arquivo in problemas:
                linhas.append(f"{arquivo['arquivo']}: {arquivo['status']}")
                
        return "\n".join(linhas)
        
    def gerar_relatorio_txt(self):
        """Salva relatório em arquivo TXT"""
        if not self.arquivos_analisados:
            messagebox.showwarning("Aviso", "Faça uma análise primeiro!")
            return
            
        arquivo = filedialog.asksaveasfilename(
            defaultextension=".txt",
            filetypes=[("Arquivos de texto", "*.txt"), ("Todos os arquivos", "*.*")],
            title="Salvar relatório TXT"
        )
        
        if arquivo:
            try:
                with open(arquivo, 'w', encoding='utf-8') as f:
                    f.write(self.gerar_relatorio_texto())
                messagebox.showinfo("Sucesso", f"Relatório salvo em: {arquivo}")
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao salvar relatório: {str(e)}")
                
    def gerar_relatorio_csv(self):
        """Salva relatório em arquivo CSV"""
        if not self.arquivos_analisados:
            messagebox.showwarning("Aviso", "Faça uma análise primeiro!")
            return
            
        arquivo = filedialog.asksaveasfilename(
            defaultextension=".csv",
            filetypes=[("Arquivos CSV", "*.csv"), ("Todos os arquivos", "*.*")],
            title="Salvar relatório CSV"
        )
        
        if arquivo:
            try:
                with open(arquivo, 'w', newline='', encoding='utf-8') as csvfile:
                    fieldnames = ['arquivo', 'tipo', 'descricao', 'cnpj_emitente', 'cnpj_destinatario', 
                                'valor', 'data_emissao', 'tamanho', 'status']
                    writer = csv.DictWriter(csvfile, fieldnames=fieldnames, delimiter=';')
                    
                    writer.writeheader()
                    for arquivo_info in self.arquivos_analisados:
                        row = {k: arquivo_info.get(k, '') for k in fieldnames}
                        writer.writerow(row)
                        
                messagebox.showinfo("Sucesso", f"Relatório CSV salvo em: {arquivo}")
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao salvar CSV: {str(e)}")
                
    def gerar_relatorio_json(self):
        """Salva relatório em arquivo JSON"""
        if not self.arquivos_analisados:
            messagebox.showwarning("Aviso", "Faça uma análise primeiro!")
            return
            
        arquivo = filedialog.asksaveasfilename(
            defaultextension=".json",
            filetypes=[("Arquivos JSON", "*.json"), ("Todos os arquivos", "*.*")],
            title="Salvar relatório JSON"
        )
        
        if arquivo:
            try:
                relatorio_completo = {
                    'metadados': {
                        'data_analise': datetime.now().isoformat(),
                        'pasta_analisada': self.pasta_selecionada.get(),
                        'total_arquivos': len(self.arquivos_analisados),
                        'versao_aplicativo': '1.0.0'
                    },
                    'estatisticas': dict(self.estatisticas),
                    'arquivos': self.arquivos_analisados
                }
                
                with open(arquivo, 'w', encoding='utf-8') as f:
                    json.dump(relatorio_completo, f, ensure_ascii=False, indent=2, default=str)
                    
                messagebox.showinfo("Sucesso", f"Relatório JSON salvo em: {arquivo}")
            except Exception as e:
                messagebox.showerror("Erro", f"Erro ao salvar JSON: {str(e)}")
                
    def limpar_resultados(self):
        """Limpa todos os resultados da análise"""
        self.arquivos_analisados = []
        self.estatisticas = defaultdict(int)
        self.dados_extraidos = []
        
        # Limpar interface
        self.text_resultados.delete(1.0, tk.END)
        
        for item in self.tree_stats.get_children():
            self.tree_stats.delete(item)
            
        for item in self.tree_detalhes.get_children():
            self.tree_detalhes.delete(item)
            
        self.progress.configure(value=0)
        self.status_var.set("Pronto para nova análise")


def main():
    root = tk.Tk()
    app = ClassificadorXML(root)
    root.mainloop()


if __name__ == "__main__":
    main()