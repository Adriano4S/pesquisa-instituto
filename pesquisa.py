import streamlit as st
import pandas as pd
from datetime import datetime
import os
import streamlit.components.v1 as components # <--- NOVO IMPORT NECESSÁRIO

# Configuração da Página
st.set_page_config(page_title="Coleta de Dados - Instituto", page_icon="📝")

# --- TRUQUE PARA RESETAR O FORMULÁRIO ---
if 'id_formulario' not in st.session_state:
    st.session_state.id_formulario = 0

st.title("📝 Formulário de Pesquisa")

# Mensagem de sucesso no topo
if 'sucesso' in st.session_state and st.session_state.sucesso:
    st.success("✅ Pesquisa salva com sucesso! O formulário foi limpo.")
    st.session_state.sucesso = False 

# --- FORMULÁRIO ---
with st.form(key=f"form_coleta_{st.session_state.id_formulario}", clear_on_submit=False):
    
    st.subheader("1. Perfil do Entrevistado")
    
    nome = st.text_input("Nome do Entrevistado", key=f"nome_{st.session_state.id_formulario}")
    
    col1, col2 = st.columns(2)
    with col1:
        idade = st.number_input("Idade", min_value=10, max_value=100, step=1, key=f"idade_{st.session_state.id_formulario}")
    with col2:
        genero = st.selectbox("Gênero", ["Selecione...", "Feminino", "Masculino", "Outro"], key=f"gen_{st.session_state.id_formulario}")
    
    st.subheader("2. Perguntas da Pesquisa")
    satisfacao = st.slider("Nota de Satisfação (0-10)", 0, 10, 5, key=f"sat_{st.session_state.id_formulario}")
    comentarios = st.text_area("Observações", key=f"obs_{st.session_state.id_formulario}")
    
    st.markdown("---")
    confirmacao = st.checkbox("Confirmo que os dados são verdadeiros.", key=f"check_{st.session_state.id_formulario}")
    
    # Botão de Envio
    enviado = st.form_submit_button("💾 Salvar e Iniciar Nova")

# --- LÓGICA DE VALIDAÇÃO E SALVAMENTO ---
if enviado:
    if not confirmacao:
        st.error("⚠️ Você precisa marcar a caixa de confirmação antes de salvar.")
    elif genero == "Selecione...":
        st.error("⚠️ Por favor, informe o gênero do entrevistado.")
    
    else:
        # Salva os dados
        novo_dado = {
            'Data_Hora': [datetime.now().strftime("%Y-%m-%d %H:%M:%S")],
            'Nome': [nome],
            'Idade': [idade],
            'Genero': [genero],
            'Satisfacao': [satisfacao],
            'Comentarios': [comentarios]
        }
        
        df_novo = pd.DataFrame(novo_dado)
        arquivo_csv = 'banco_de_dados_pesquisa.csv'
        
        if not os.path.isfile(arquivo_csv):
            df_novo.to_csv(arquivo_csv, index=False)
        else:
            df_novo.to_csv(arquivo_csv, mode='a', header=False, index=False)
        
        # --- PREPARA O RESET ---
        st.session_state.id_formulario += 1
        st.session_state.sucesso = True
        
        # --- O TRUQUE DO SCROLL (JAVASCRIPT) ---
        # Isso injeta um script que força a barra de rolagem para o topo (0,0)
        js = '''
        <script>
            var body = window.parent.document.querySelector(".main");
            console.log(body);
            body.scrollTop = 0;
        </script>
        '''
        components.html(js)
        
        # Recarrega a página para aplicar a limpeza
        st.rerun()