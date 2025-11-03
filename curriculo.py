import streamlit as st
from docx import Document
from docx.shared import Pt, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH
import io
from datetime import datetime
import locale

# === FORÇAR LOCALIZAÇÃO PT-BR ===
try:
    locale.setlocale(locale.LC_TIME, 'pt_BR.UTF-8')
except:
    try:
        locale.setlocale(locale.LC_TIME, 'Portuguese_Brazil.1252')
    except:
        pass

# === INTERVALO DE DATAS ===
MIN_DATE = datetime(1900, 1, 1)
MAX_DATE = datetime(2030, 12, 31)

# === Configuração ===
st.set_page_config(page_title="Gerador de Currículo", layout="centered")
st.title("Gerador de Currículo (Modelo Profissional)")

# === Session State ===
if 'telefones' not in st.session_state:
    st.session_state.telefones = [""]  # pelo menos 1 telefone
if 'experiencias' not in st.session_state:
    st.session_state.experiencias = []
if 'formacoes' not in st.session_state:
    st.session_state.formacoes = []

# === Funções de Controle ===
def add_telefone():
    st.session_state.telefones.append("")
    st.rerun()

def remove_telefone(idx):
    if len(st.session_state.telefones) > 1:
        st.session_state.telefones.pop(idx)
        st.rerun()

def add_experiencia():
    st.session_state.experiencias.append({
        'cargo': '', 'empresa': '', 'inicio': datetime.today(), 'fim': datetime.today(),
        'atual': False, 'atividades': ''
    })
    st.rerun()

def remove_experiencia(idx):
    st.session_state.experiencias.pop(idx)
    st.rerun()

def add_formacao():
    st.session_state.formacoes.append({
        'curso': '', 'instituicao': '', 'inicio': datetime.today(),
        'conclusao': datetime.today(), 'em_andamento': False
    })
    st.rerun()

def remove_formacao(idx):
    st.session_state.formacoes.pop(idx)
    st.rerun()

# === BLOQUEAR ENTER ===
js_block_enter = """
<script>
    document.addEventListener('DOMContentLoaded', function() {
        const form = document.querySelector('form');
        if (form) {
            form.addEventListener('keydown', function(e) {
                if (e.key === 'Enter' && e.target.tagName !== 'TEXTAREA') {
                    e.preventDefault();
                }
            });
        }
    });
</script>
"""
st.components.v1.html(js_block_enter, height=0)

# ========================================
# === BOTÕES DE ADICIONAR (FORA DO FORM) ===
# ========================================
st.markdown("### Adicionar Seções")
col_add1, col_add2, col_add3 = st.columns(3)
with col_add1:
    if st.button("Adicionar Experiência", type="secondary"):
        add_experiencia()
with col_add2:
    if st.button("Adicionar Formação", type="secondary"):
        add_formacao()
with col_add3:
    if st.button("Adicionar Telefone", type="secondary"):
        add_telefone()

# ========================================
# === FORMULÁRIO (SEM NENHUM BOTÃO) ===
# ========================================
with st.form(key="curriculo_form", clear_on_submit=False):
    st.header("Informações Pessoais")
    col1, col2 = st.columns(2)
    with col1:
        nome = st.text_input("Nome Completo *", placeholder="IBSON MICHEL TRINDADE CRUZ")
    with col2:
        email = st.text_input("E-mail *", placeholder="exemplo@email.com")

    # === TELEFONES (SÓ INPUTS) ===
    st.markdown("**Telefones * (adicione quantos precisar)**")
    for i, tel in enumerate(st.session_state.telefones):
        col_t1, col_t2 = st.columns([4, 1])
        with col_t1:
            valor = st.text_input(
                f"Telefone {i+1}",
                value=tel,
                key=f"tel_{i}",
                placeholder="(99) 99999-9999"
            )
            st.session_state.telefones[i] = valor  # atualiza em tempo real
        with col_t2:
            st.write("")  # espaço vazio (botão removido)

    endereco = st.text_input("Endereço Completo *", placeholder="Rua, Bairro, Cidade - UF")

    st.markdown("---")
    st.header("Objetivo Profissional")
    objetivo = st.text_area("Resumo do objetivo", height=80, placeholder="Busco uma oportunidade...")

    st.markdown("---")
    st.header("Experiência Profissional")
    if not st.session_state.experiencias:
        st.caption("Use o botão acima para adicionar")
    for i, exp in enumerate(st.session_state.experiencias):
        with st.expander(f"Experiência {i+1}", expanded=True):
            exp['cargo'] = st.text_input("Cargo", value=exp.get('cargo', ''), key=f"cargo_{i}")
            exp['empresa'] = st.text_input("Empresa", value=exp.get('empresa', ''), key=f"empresa_{i}")
            col_d1, col_d2 = st.columns(2)
            with col_d1:
                exp['inicio'] = st.date_input("Início", value=exp.get('inicio'), min_value=MIN_DATE, max_value=MAX_DATE, key=f"inicio_{i}")
            with col_d2:
                exp['fim'] = st.date_input("Fim", value=exp.get('fim'), min_value=MIN_DATE, max_value=MAX_DATE, key=f"fim_{i}")
            exp['atual'] = st.checkbox("Emprego atual", value=exp.get('atual', False), key=f"atual_{i}")
            exp['atividades'] = st.text_area("Atividades", height=70, key=f"ativ_{i}", placeholder="• Item 1\n• Item 2")

    st.markdown("---")
    st.header("Formação Acadêmica")
    if not st.session_state.formacoes:
        st.caption("Use o botão acima para adicionar")
    for i, form in enumerate(st.session_state.formacoes):
        with st.expander(f"Formação {i+1}", expanded=True):
            form['curso'] = st.text_input("Curso", value=form.get('curso', ''), key=f"curso_{i}")
            form['instituicao'] = st.text_input("Instituição", value=form.get('instituicao', ''), key=f"inst_{i}")
            col_d1, col_d2 = st.columns(2)
            with col_d1:
                form['inicio'] = st.date_input("Início", value=form.get('inicio'), min_value=MIN_DATE, max_value=MAX_DATE, key=f"inicio_f_{i}")
            with col_d2:
                form['conclusao'] = st.date_input("Conclusão", value=form.get('conclusao'), min_value=MIN_DATE, max_value=MAX_DATE, key=f"conclusao_{i}")
            form['em_andamento'] = st.checkbox("Em andamento", value=form.get('em_andamento', False), key=f"andamento_{i}")

    st.markdown("---")
    st.header("Cursos Complementares")
    cursos_extra = st.text_area("Cursos (um por linha)", height=70, placeholder="Informática Básica\nPacote Office")
    st.caption("No Word: será lista numerada")

    st.markdown("---")
    st.header("Habilidades")
    habilidades = st.text_area("Habilidades (uma por linha)", height=80, placeholder="Manutenção elétrica\nWord, Excel")
    st.caption("No Word: será lista numerada")

    st.markdown("---")
    st.header("Informações Adicionais")
    adicionais = st.text_area("Outras informações (uma por linha)", height=70, placeholder="Disponibilidade imediata")
    st.caption("No Word: texto corrido")

    # BOTÃO GERAR
    col1, col2, col3 = st.columns([1, 2, 1])
    with col2:
        submitted = st.form_submit_button("Gerar Currículo em Word", use_container_width=True)

# ========================================
# === BOTÕES DE REMOVER (FORA DO FORM) ===
# ========================================
st.markdown("---")

# REMOVER TELEFONES
if len(st.session_state.telefones) > 1:
    st.markdown("#### Remover Telefone")
    cols = st.columns(len(st.session_state.telefones))
    for i, col in enumerate(cols):
        if col.button(f"Remover Tel. {i+1}", key=f"del_tel_{i}", type="secondary"):
            remove_telefone(i)

# REMOVER EXPERIÊNCIAS
if st.session_state.experiencias:
    st.markdown("#### Remover Experiência")
    cols = st.columns(len(st.session_state.experiencias))
    for i, col in enumerate(cols):
        if col.button(f"Remover Exp. {i+1}", key=f"del_exp_{i}", type="secondary"):
            remove_experiencia(i)

# REMOVER FORMAÇÕES
if st.session_state.formacoes:
    st.markdown("#### Remover Formação")
    cols = st.columns(len(st.session_state.formacoes))
    for i, col in enumerate(cols):
        if col.button(f"Remover Form. {i+1}", key=f"del_form_{i}", type="secondary"):
            remove_formacao(i)

# ========================================
# === GERAÇÃO DO WORD ===
# ========================================
if submitted:
    telefones_validos = [t.strip() for t in st.session_state.telefones if t.strip()]
    if not (nome and email and endereco and telefones_validos):
        st.error("Preencha todos os campos obrigatórios (*).")
    else:
        doc = Document()
        for section in doc.sections:
            section.top_margin = section.bottom_margin = section.left_margin = section.right_margin = Inches(0.7)

        style = doc.styles['Normal']
        style.font.name = 'Times New Roman'
        style.font.size = Pt(11)

        # NOME
        p = doc.add_paragraph(nome.upper())
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.runs[0].bold = True
        p.runs[0].font.size = Pt(14)

        # CONTATO
        telefones_str = " | ".join(telefones_validos)
        p = doc.add_paragraph(f"{endereco} | {telefones_str} | {email}")
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        for r in p.runs:
            r.font.size = Pt(10)

        doc.add_paragraph()

        # OBJETIVO
        if objetivo.strip():
            h = doc.add_paragraph("OBJETIVO PROFISSIONAL")
            h.runs[0].bold = True
            doc.add_paragraph(objetivo)

        # EXPERIÊNCIA
        if st.session_state.experiencias:
            h = doc.add_paragraph("EXPERIÊNCIA PROFISSIONAL")
            h.runs[0].bold = True
            for exp in st.session_state.experiencias:
                if exp['cargo'] and exp['empresa']:
                    p = doc.add_paragraph()
                    p.add_run(f"{exp['cargo']} - {exp['empresa']}").bold = True
                    periodo = "Atual" if exp['atual'] else exp['fim'].strftime("%m/%Y")
                    doc.add_paragraph(f"Período: {exp['inicio'].strftime('%m/%Y')} - {periodo}").runs[0].italic = True
                    for linha in exp['atividades'].strip().split('\n'):
                        if linha.strip():
                            doc.add_paragraph(linha.strip(), style='List Bullet')

        # FORMAÇÃO
        if st.session_state.formacoes:
            h = doc.add_paragraph("FORMAÇÃO ACADÊMICA")
            h.runs[0].bold = True
            for f in st.session_state.formacoes:
                if f['curso'] and f['instituicao']:
                    p = doc.add_paragraph()
                    p.add_run(f"{f['curso']} - {f['instituicao']}").bold = True
                    periodo = f"{f['inicio'].strftime('%m/%Y')} - {f['conclusao'].strftime('%m/%Y')} (em andamento)" if f['em_andamento'] else f"{f['inicio'].strftime('%m/%Y')} - {f['conclusao'].strftime('%m/%Y')}"
                    doc.add_paragraph(f"Período: {periodo}").runs[0].italic = True
            doc.add_paragraph()

        # CURSOS
        if cursos_extra.strip():
            h = doc.add_paragraph("CURSOS COMPLEMENTARES")
            h.runs[0].bold = True
            linhas = [l.strip() for l in cursos_extra.split('\n') if l.strip()]
            for i, linha in enumerate(linhas, 1):
                p = doc.add_paragraph(f"{i}. {linha}")
                p.paragraph_format.left_indent = Inches(0.3)

        # HABILIDADES
        if habilidades.strip():
            h = doc.add_paragraph("HABILIDADES")
            h.runs[0].bold = True
            linhas = [l.strip() for l in habilidades.split('\n') if l.strip()]
            for i, linha in enumerate(linhas, 1):
                p = doc.add_paragraph(f"{i}. {linha}")
                p.paragraph_format.left_indent = Inches(0.3)

        # ADICIONAIS
        if adicionais.strip():
            h = doc.add_paragraph("INFORMAÇÕES ADICIONAIS")
            h.runs[0].bold = True
            doc.add_paragraph(adicionais.strip())

        # DOWNLOAD
        buffer = io.BytesIO()
        doc.save(buffer)
        buffer.seek(0)

        st.success("Currículo gerado com sucesso!")
        st.download_button(
            label="Baixar Currículo em Word (.docx)",
            data=buffer,
            file_name=f"Curriculo_{nome.replace(' ', '_')}.docx",
            mime="application/vnd.openxmlformats-officedocument.wordprocessingml.document",
            use_container_width=True
        )