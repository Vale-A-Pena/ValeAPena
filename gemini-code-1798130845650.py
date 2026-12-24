import json
import os
import shutil

for d in [
    'repo_build/assets',
    'repo_build/scripts',
    'repo_build/data',
    'repo_build/.github/workflows',
]:
    os.makedirs(d, exist_ok=True)

# Copy cropped circular logo & favicon from previous turn's outputs
shutil.copy('input_file_3.png', 'repo_build/assets/logo.png')
shutil.copy('input_file_2.png', 'repo_build/assets/favicon.png')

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

# 4. data/manual_ofertas.json
manual_example = {
    "instrucoes": "Enquanto aguarda aprovação das APIs (ou para destacar ofertas VIP), adicione objetos reais dentro de 'ofertas'. Exemplo de campos: id, titulo, loja ('Shopee' ou 'Amazon'), categoria, preco_de, preco_por, desconto, pagamento, selo ('VALE MUITO', 'SUPER OFERTA', 'VALE A PENA' ou 'BARATO'), nota_verificacao, cupom, imagem (URL https da foto), link (seu link de afiliado), quente (true/false).",
    "ofertas": []
}
with open('repo_build/data/manual_ofertas.json', 'w', encoding='utf-8') as f:
    json.dump(manual_example, f, ensure_ascii=False, indent=2)

# 5. data/ofertas.json
initial_ofertas = {
    "meta": {
        "atualizado_em": "2026-12-24T13:45:00-03:00",
        "modo": "demonstracao",
        "lojas_ativas": ["Shopee", "Amazon"],
        "mensagem": "Seleção inicial para publicar o site e obter o link oficial para cadastro na Shopee Afiliados e Amazon Associados."
    },
    "cupons": [
        {
            "loja": "Shopee",
            "codigo": "NO-APP",
            "titulo": "Central de Cupons e Frete Grátis da Shopee",
            "descricao": "Resgate cupons diários de frete grátis e desconto diretamente na central oficial da Shopee antes de concluir o pedido.",
            "link": "https://shopee.com.br/m/cupom-de-desconto",
            "destaque": "ATUALIZADO"
        },
        {
            "loja": "Amazon",
            "codigo": "DEALS-BR",
            "titulo": "Ofertas do Dia e cupons de página na Amazon",
            "descricao": "Confira ofertas relâmpago e marque cupons disponíveis diretamente na página de cada produto Amazon.",
            "link": "https://www.amazon.com.br/deals",
            "destaque": "OFERTAS DO DIA"
        }
    ],
    "ofertas": [
        {
            "id": "demo-amz-1",
            "titulo": "Fritadeira Elétrica Air Fryer 4L a 5L — Confira os melhores modelos",
            "loja": "Amazon",
            "categoria": "Casa & Cozinha",
            "preco_de": 449.90,
            "preco_por": 269.90,
            "desconto": 40,
            "pagamento": "Consulte parcelamento sem juros na loja",
            "selo": "VALE MUITO",
            "nota_verificacao": "Faixa de referência • confira valor atual",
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
            "nota_verificacao": "Faixa de referência • confira cupom de frete",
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
            "nota_verificacao": "Faixa de referência • verifique estoque e vendedor",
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
            "titulo": "Smart TV 55\" 4K UHD — Modelos mais buscados em destaque",
            "loja": "Amazon",
            "categoria": "Eletrônicos",
            "preco_de": 3299.00,
            "preco_por": 2299.00,
            "desconto": 30,
            "pagamento": "Consulte frete e parcelamento no cartão",
            "selo": "VALE A PENA",
            "nota_verificacao": "Faixa de referência • verifique voltagem e garantia",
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
            "pagamento": "Priorize vendedores oficiais",
            "selo": "VALE MUITO",
            "nota_verificacao": "Faixa de referência • confira nota do vendedor",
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
            "nota_verificacao": "Faixa de referência • compare memória e tela",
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
            "nota_verificacao": "Faixa de referência • confira tabela de tamanhos",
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
            "nota_verificacao": "Faixa de referência • confira avaliações reais",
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

# Verify copied PNG assets
from PIL import Image
for name in ['logo.png', 'favicon.png']:
    im = Image.open(f'repo_build/assets/{name}')
    print(name, im.size, im.mode, 'corner alpha:', im.getpixel((0, 0))[3])