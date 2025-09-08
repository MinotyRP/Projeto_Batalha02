import streamlit as st
import pandas as pd
import random

st.set_page_config(page_title="Batalha Épica", layout="centered")
st.sidebar.title('⚔️ Batalha de Titãs')

# Personagens com stats, habilidades e imagens
personagens = {
    "Guerreiro": {
        "vida": 150,
        "ataque": 20,
        "defesa": 15,
        "imagem": "https://i.imgur.com/1XKQJ1k.png",  # Substitua por URL real
        "habilidades": {
            "Golpe Forte": {"tipo": "dano", "valor": 25, "descricao": "Um ataque forte que causa dano alto."},
            "Bloquear": {"tipo": "defesa", "valor": 1, "descricao": "Bloqueia o próximo ataque do boss."},
            "Provocar": {"tipo": "provocar", "valor": 0, "descricao": "Reduz o ataque do boss no próximo turno."}
        }
    },
    "Mago": {
        "vida": 100,
        "ataque": 30,
        "defesa": 7,
        "imagem": "https://i.imgur.com/4nj3hPk.png",
        "habilidades": {
            "Bola de Fogo": {"tipo": "dano", "valor": 35, "descricao": "Um ataque mágico poderoso."},
            "Escudo Arcano": {"tipo": "defesa", "valor": 1, "descricao": "Anula o próximo ataque do boss."},
            "Enfraquecer": {"tipo": "debuff", "valor": 5, "descricao": "Reduz a defesa do boss no próximo turno."}
        }
    },
    "Arqueiro": {
        "vida": 120,
        "ataque": 22,
        "defesa": 10,
        "imagem": "https://i.imgur.com/AVOY6RY.png",
        "habilidades": {
            "Tiro Rápido": {"tipo": "dano", "valor": 20, "descricao": "Vários tiros que causam dano moderado."},
            "Esquiva": {"tipo": "defesa", "valor": 1, "descricao": "Evita o próximo ataque do boss."},
            "Tiro Preciso": {"tipo": "dano_duplo", "valor": 40, "descricao": "Causa o dobro de dano se o boss atacar."}
        }
    }
}

# Boss com ataques diferentes para cada personagem
bosses = {
    "Guerreiro": {
        "nome": "Boss do Guerreiro",
        "vida": 150,
        "ataque": 25,
        "defesa": 10,
        "ataques": [
            {"nome": "Investida", "tipo": "dano", "valor": 20, "descricao": "Ataque direto e forte."},
            {"nome": "Fúria Crescente", "tipo": "buff_ataque", "valor": 10, "descricao": "Aumenta o ataque do boss."},
            {"nome": "Defesa Rígida", "tipo": "buff_defesa", "valor": 10, "descricao": "Aumenta a defesa do boss."}
        ]
    },
    "Mago": {
        "nome": "Boss do Mago",
        "vida": 120,
        "ataque": 30,
        "defesa": 8,
        "ataques": [
            {"nome": "Rajada Mágica", "tipo": "dano", "valor": 25, "descricao": "Ataque mágico poderoso."},
            {"nome": "Barreira Mágica", "tipo": "buff_defesa", "valor": 12, "descricao": "Aumenta a defesa do boss."},
            {"nome": "Maldição", "tipo": "debuff_ataque", "valor": 8, "descricao": "Reduz ataque do jogador."}
        ]
    },
    "Arqueiro": {
        "nome": "Boss do Arqueiro",
        "vida": 130,
        "ataque": 22,
        "defesa": 12,
        "ataques": [
            {"nome": "Tiro Preciso", "tipo": "dano", "valor": 18, "descricao": "Ataque rápido e certeiro."},
            {"nome": "Mira Concentrada", "tipo": "buff_ataque", "valor": 15, "descricao": "Aumenta o ataque do boss."},
            {"nome": "Esquiva Ágil", "tipo": "buff_defesa", "valor": 15, "descricao": "Aumenta a defesa do boss."}
        ]
    }
}

# Reiniciar estado quando necessário
if "fase" not in st.session_state:
    st.session_state.fase = "selecao"  # 'selecao' ou 'batalha'

if "personagem" not in st.session_state:
    st.session_state.personagem = None

if "vida_jogador" not in st.session_state:
    st.session_state.vida_jogador = 0

if "vida_boss" not in st.session_state:
    st.session_state.vida_boss = 0

if "ataque_boss" not in st.session_state:
    st.session_state.ataque_boss = 0

if "defesa_boss" not in st.session_state:
    st.session_state.defesa_boss = 0

if "ataque_jogador" not in st.session_state:
    st.session_state.ataque_jogador = 0

if "defesa_jogador" not in st.session_state:
    st.session_state.defesa_jogador = 0

if "turno_iniciado" not in st.session_state:
    st.session_state.turno_iniciado = False

if "intencao_boss" not in st.session_state:
    st.session_state.intencao_boss = None

if "acao_jogador" not in st.session_state:
    st.session_state.acao_jogador = None

if "buff_ataque_boss" not in st.session_state:
    st.session_state.buff_ataque_boss = 0

if "buff_defesa_boss" not in st.session_state:
    st.session_state.buff_defesa_boss = 0

if "debuff_ataque_jogador" not in st.session_state:
    st.session_state.debuff_ataque_jogador = 0

if "defesa_ativa" not in st.session_state:
    st.session_state.defesa_ativa = False

if "parry_ativo" not in st.session_state:
    st.session_state.parry_ativo = False

# Função para resetar o jogo
def reset_game():
    st.session_state.fase = "selecao"
    st.session_state.personagem = None
    st.session_state.vida_jogador = 0
    st.session_state.vida_boss = 0
    st.session_state.ataque_boss = 0
    st.session_state.defesa_boss = 0
    st.session_state.ataque_jogador = 0
    st.session_state.defesa_jogador = 0
    st.session_state.turno_iniciado = False
    st.session_state.intencao_boss = None
    st.session_state.acao_jogador = None
    st.session_state.buff_ataque_boss = 0
    st.session_state.buff_defesa_boss = 0
    st.session_state.debuff_ataque_jogador = 0
    st.session_state.defesa_ativa = False
    st.session_state.parry_ativo = False

# Tela de seleção de personagem
if st.session_state.fase == "selecao":
    st.header("Escolha seu personagem")

    col1, col2, col3 = st.columns(3)
    personagens_lista = list(personagens.keys())

    for i, nome in enumerate(personagens_lista):
        with [col1, col2, col3][i]:
            st.image(personagens[nome]["imagem"], width=150)
            st.write(f"### {nome}")
            st.write(f"Vida: {personagens[nome]['vida']}")
            st.write(f"Ataque: {personagens[nome]['ataque']}")
            st.write(f"Defesa: {personagens[nome]['defesa']}")
            for hab_nome, hab_info in personagens[nome]["habilidades"].items():
                st.write(f"- **{hab_nome}**: {hab_info['descricao']}")
            if st.button(f"Selecionar {nome}"):
                st.session_state.personagem = nome
                # Inicializa os status do jogador e boss
                st.session_state.vida_jogador = personagens[nome