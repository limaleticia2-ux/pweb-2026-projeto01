from django.shortcuts import render

site = {
    'titulo': 'Seleção Brasileira Feminina de Futsal',
    'descricao': 'Site sobre a Seleção Brasileira Feminina de Futsal.',
    'autores': 'Letícia da Silva Lima e Clara',
    'materia': 'Programação Web',
    'ano': 2026,
}

jogadoras = [
    {
        'nome': 'Amandinha',
        'idade': 31,
        'posicao': 'Ala',
        'nascimento': 'Fortaleza - CE',
        'foto': 'img/amandinha.jpg'
    },
    {
        'nome': 'Bia Souza',
        'idade': 27,
        'posicao': 'Fixa',
        'nascimento': 'São Paulo - SP',
        'foto': 'img/biasouza.jpg'
    },
    {
        'nome': 'Diana Santos',
        'idade': 30,
        'posicao': 'Goleira',
        'nascimento': 'Recife - PE',
        'foto': 'img/dianasantos.jpg'
    },
    {
        'nome': 'Emilly Marcondes',
        'idade': 24,
        'posicao': 'Ala',
        'nascimento': 'Curitiba - PR',
        'foto': 'img/emilly.jpg'
    },
    {
        'nome': 'Natalinha',
        'idade': 28,
        'posicao': 'Pivô',
        'nascimento': 'São Paulo - SP',
        'foto': 'img/natalinha.jpg'
    },
    {
        'nome': 'Camila Martins',
        'idade': 26,
        'posicao': 'Ala',
        'nascimento': 'Belo Horizonte - MG',
        'foto': 'img/camila.jpg'
    },
    {
        'nome': 'Vanin',
        'idade': 29,
        'posicao': 'Fixa',
        'nascimento': 'Chapecó - SC',
        'foto': 'img/vanin.jpg'
    },
    {
        'nome': 'Luana Moura',
        'idade': 25,
        'posicao': 'Ala',
        'nascimento': 'Rio de Janeiro - RJ',
        'foto': 'img/luana.jpg'
    },
    {
        'nome': 'Taty',
        'idade': 32,
        'posicao': 'Goleira',
        'nascimento': 'São Paulo - SP',
        'foto': 'img/taty.jpg'
    },
    {
        'nome': 'Bianca',
        'idade': 36,
        'posicao': 'Goleira',
        'nascimento': 'Cascave - PR',
        'foto': 'img/biancag.jpg'
    },
    {
        'nome': 'Lucileia',
        'idade': 42,
        'posicao': 'Pivô',
        'nascimento': ' Santo Ângelo - RS',
        'foto': 'img/lucileia.jpg'
    },
]

def inicio(request):
    return render(request, 'inicio.html', {
        'site': site
    })

def equipe(request):
    return render(request, 'equipe.html', {
        'site': site,
        'jogadoras': jogadoras
    })

def sobre(request):
    return render(request, 'sobre.html', {
        'site': site
    })