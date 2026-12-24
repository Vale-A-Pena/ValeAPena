import json
import os

# 1. .nojekyll
with open('repo_build/.nojekyll', 'w', encoding='utf-8') as f:
    f.write('')

# 2. scripts/requirements.txt
with open('repo_build/scripts/requirements.txt', 'w', encoding='utf-8') as f:
    f.write('requests>=2.31.0\n')

# 3. scripts/config.json
config = {
    "limite_por_palavra": 6,
    "limite_total_ofertas": 60,
    "desconto_minimo_percentual": 10,
    "categorias_monitoradas": [
        {"termo": "air fryer", "categoria": "Casa & Cozinha", "lojas": ["Shopee", "Amazon"]},
        {"termo": "fone bluetooth", "categoria": "Eletrônicos", "lojas": ["Shopee", "Amazon"]},
        {"termo": "smartphone", "categoria": "Smartphones", "lojas": ["Shopee", "Amazon"]},
        {"termo": "notebook", "categoria": "Notebooks", "lojas": ["Amazon", "Shopee"]},
        {"termo": "playstation 5", "categoria": "Games & Consoles", "lojas": ["Amazon", "Shopee"]},
        {"termo": "smart tv 4k", "categoria": "Eletrônicos", "lojas": ["Amazon", "Shopee"]},
        {"termo": "tenis corrida", "categoria": "Moda & Calçados", "lojas": ["Shopee", "Amazon"]},
        {"termo": "cafeteira eletrica", "categoria": "Casa & Cozinha", "lojas": ["Shopee", "Amazon"]}
    ]
}
with open('repo_build/scripts/config.json', 'w', encoding='utf-8') as f:
    json.dump(config, f, ensure_ascii=False, indent=2)

# 4. data/manual_ofertas.json (for pasting real affiliate links immediately while waiting for API approval)
manual_example = {
    "instrucoes": "Cole suas ofertas reais com link de afiliado dentro do array 'ofertas'. Deixe vazio [] se quiser usar apenas a coleta automática ou os itens iniciais.",
    "ofertas": []
}
with open('repo_build/data/manual_ofertas.json', 'w', encoding='utf-8') as f:
    json.dump(manual_example, f, ensure_ascii=False, indent=2)

# 5. data/ofertas.json (clean initial showcase using valid search URLs — no broken 404 product links)
initial_ofertas = {
    "meta": {
        "atualizado_em": "2026-12-24T13:45:00-03:00",
        "modo": "demonstracao",
        "lojas_ativas": ["Shopee", "Amazon"],
        "mensagem": "Seleção inicial para ativação do site e cadastro nos programas de afiliados Shopee e Amazon. Adicione links reais em data/manual_ofertas.json ou ative as APIs nos Secrets do GitHub."
    },
    "cupons": [
        {
            "loja": "Shopee",
            "codigo": "VER-NO-APP",
            "titulo": "Cupons diários de Frete Grátis e desconto na Shopee",
            "descricao": "Confira os cupons ativos diretamente na central de cupons da Shopee antes de finalizar o pedido.",
            "link": "https://shopee.com.br/m/cupom-de-desconto",
            "destaque": "ATUALIZADO"
        },
        {
            "loja": "Amazon",
            "codigo": "PRIME-BR",
            "titulo": "Ofertas do Dia e cupons de página na Amazon",
            "descricao": "Muitos itens oferecem cupom aplicável direto na página do produto antes do checkout.",
            "link": "https://www.amazon.com.br/deals",
            "destaque": "OFERTAS DO DIA"
        }
    ],
    "ofertas": [
        {
            "id": "demo-amz-1",
            "titulo": "Fritadeira Elétrica Air Fryer 4L a 5L — Confira os menores preços",
            "loja": "Amazon",
            "categoria": "Casa & Cozinha",
            "preco_de": 449.90,
            "preco_por": 269.90,
            "desconto": 40,
            "pagamento": "Consulte parcelamento sem juros na loja",
            "selo": "VALE MUITO",
            "nota_verificacao": "Seleção inicial • verifique preço atual",
            "cupom": "",
            "imagem": "",
            "icone": "airfryer",
            "link": "https://www.amazon.com.br/s?k=air+fryer+4l",
            "atualizado_em": "2026-12-24T13:30:00-03:00",
            "quente": True,
            "demo": True
        },
        {
            "id": "demo-shp-1",
            "titulo": "Fone de Ouvido Bluetooth TWS com Cancelamento de Ruído",
            "loja": "Shopee",
            "categoria": "Eletrônicos",
            "preco_de": 229.90,
            "preco_por": 119.90,
            "desconto": 48,
            "pagamento": "À vista ou parcelado no app Shopee",
            "selo": "SUPER OFERTA",
            "nota_verificacao": "Seleção inicial • verifique cupom de frete",
            "cupom": "",
            "imagem": "",
            "icone": "headphone",
            "link": "https://shopee.com.br/search?keyword=fone%20bluetooth",
            "atualizado_em": "2026-12-24T13:20:00-03:00",
            "quente": True,
            "demo": True
        },
        {
            "id": "demo-amz-2",
            "titulo": "Console PlayStation 5 Slim 1TB — Comparativo de ofertas",
            "loja": "Amazon",
            "categoria": "Games & Consoles",
            "preco_de": 4499.00,
            "preco_por": 3499.00,
            "desconto": 22,
            "pagamento": "Consulte condições de parcelamento",
            "selo": "VALE A PENA",
            "nota_verificacao": "Seleção inicial • verifique estoque e vendedor",
            "cupom": "",
            "imagem": "",
            "icone": "console",
            "link": "https://www.amazon.com.br/s?k=playstation+5+slim",
            "atualizado_em": "2026-12-24T13:15:00-03:00",
            "quente": True,
            "demo": True
        },
        {
            "id": "demo-amz-3",
            "titulo": "Smart TV 55\" 4K UHD — Modelos mais buscados em promoção",
            "loja": "Amazon",
            "categoria": "Eletrônicos",
            "preco_de": 3299.00,
            "preco_por": 2299.00,
            "desconto": 30,
            "pagamento": "Consulte frete e parcelamento no cartão",
            "selo": "VALE A PENA",
            "nota_verificacao": "Seleção inicial • verifique voltagem e garantia",
            "cupom": "",
            "imagem": "",
            "icone": "tv",
            "link": "https://www.amazon.com.br/s?k=smart+tv+55+4k",
            "atualizado_em": "2026-12-24T13:10:00-03:00",
            "quente": True,
            "demo": True
        },
        {
            "id": "demo-shp-2",
            "titulo": "Smartphone 128GB / 256GB — Lojas oficiais e nacionais",
            "loja": "Shopee",
            "categoria": "Smartphones",
            "preco_de": 1899.00,
            "preco_por": 1299.00,
            "desconto": 32,
            "pagamento": "Consulte selo Shopee Oficial",
            "selo": "VALE MUITO",
            "nota_verificacao": "Seleção inicial • confira nota do vendedor",
            "cupom": "",
            "imagem": "",
            "icone": "phone",
            "link": "https://shopee.com.br/search?keyword=smartphone%20128gb",
            "atualizado_em": "2026-12-24T12:55:00-03:00",
            "quente": True,
            "demo": True
        },
        {
            "id": "demo-amz-4",
            "titulo": "Notebook para Estudo e Trabalho — SSD 512GB / 8GB+ RAM",
            "loja": "Amazon",
            "categoria": "Notebooks",
            "preco_de": 3499.00,
            "preco_por": 2499.00,
            "desconto": 29,
            "pagamento": "Consulte parcelamento sem juros",
            "selo": "BARATO",
            "nota_verificacao": "Seleção inicial • compare versões de memória",
            "cupom": "",
            "imagem": "",
            "icone": "laptop",
            "link": "https://www.amazon.com.br/s?k=notebook+ssd+512gb",
            "atualizado_em": "2026-12-24T12:40:00-03:00",
            "quente": False,
            "demo": True
        },
        {
            "id": "demo-shp-3",
            "titulo": "Tênis de Corrida e Caminhada Masculino e Feminino",
            "loja": "Shopee",
            "categoria": "Moda & Calçados",
            "preco_de": 299.90,
            "preco_por": 149.90,
            "desconto": 50,
            "pagamento": "Confira cupons de frete grátis",
            "selo": "SUPER OFERTA",
            "nota_verificacao": "Seleção inicial • confira tabela de tamanhos",
            "cupom": "",
            "imagem": "",
            "icone": "shoe",
            "link": "https://shopee.com.br/search?keyword=tenis%20corrida",
            "atualizado_em": "2026-12-24T12:25:00-03:00",
            "quente": True,
            "demo": True
        },
        {
            "id": "demo-shp-4",
            "titulo": "Cafeteira Elétrica Programável — Ofertas em destaque",
            "loja": "Shopee",
            "categoria": "Casa & Cozinha",
            "preco_de": 219.90,
            "preco_por": 129.90,
            "desconto": 41,
            "pagamento": "Consulte voltagem 127V / 220V",
            "selo": "BARATO",
            "nota_verificacao": "Seleção inicial • confira avaliações reais",
            "cupom": "",
            "imagem": "",
            "icone": "coffee",
            "link": "https://shopee.com.br/search?keyword=cafeteira%20eletrica",
            "atualizado_em": "2026-12-24T12:10:00-03:00",
            "quente": False,
            "demo": True
        }
    ]
}
with open('repo_build/data/ofertas.json', 'w', encoding='utf-8') as f:
    json.dump(initial_ofertas, f, ensure_ascii=False, indent=2)

print("JSON & config files written successfully.")