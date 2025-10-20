from django.shortcuts import render
from django.http import JsonResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response

# Dados de exemplo - Em um projeto real, isso viria de um banco de dados
QUIZ_QUESTIONS = [
    {
        'id': 1,
        'question': 'Qual é a melhor prática para criar uma senha forte?',
        'options': [
            'Usar apenas números',
            'Usar uma combinação de letras maiúsculas, minúsculas, números e símbolos',
            'Usar o mesmo senha em todas as contas',
            'Usar seu nome e data de nascimento'
        ],
        'correct_answer': 1  # índice da resposta correta
    },
    {
        'id': 2,
        'question': 'O que é phishing?',
        'options': [
            'Um tipo de peixe',
            'Um novo aplicativo de mensagens',
            'Uma técnica de ataque que tenta enganar pessoas para revelar informações sensíveis',
            'Um programa antivírus'
        ],
        'correct_answer': 2
    },
    # Adicione mais perguntas aqui
]

PROTECTION_TIPS = [
    {
        'id': 1,
        'title': 'Mantenha suas senhas seguras',
        'description': 'Use senhas fortes e diferentes para cada conta. Considere usar um gerenciador de senhas.',
        'importance': 'Alta'
    },
    {
        'id': 2,
        'title': 'Ative a autenticação de dois fatores',
        'description': 'Sempre que possível, ative a autenticação de dois fatores para uma camada extra de segurança.',
        'importance': 'Alta'
    },
    {
        'id': 3,
        'title': 'Mantenha seu software atualizado',
        'description': 'Atualize regularmente seu sistema operacional e aplicativos para corrigir vulnerabilidades de segurança.',
        'importance': 'Média'
    }
]

@api_view(['GET'])
def get_quiz_questions(request):
    """Retorna todas as perguntas do quiz."""
    return Response(QUIZ_QUESTIONS)

@api_view(['POST'])
def check_answer(request):
    """Verifica se a resposta está correta."""
    question_id = request.data.get('question_id')
    user_answer = request.data.get('answer')
    
    # Encontra a questão correspondente
    question = next((q for q in QUIZ_QUESTIONS if q['id'] == question_id), None)
    
    if not question:
        return Response({'error': 'Questão não encontrada'}, status=404)
    
    is_correct = user_answer == question['correct_answer']
    return Response({
        'correct': is_correct,
        'message': 'Resposta correta!' if is_correct else 'Tente novamente!'
    })

@api_view(['GET'])
def get_protection_tips(request):
    """Retorna todas as dicas de proteção."""
    return Response(PROTECTION_TIPS)

# View para servir o frontend React
def index(request):
    """Renderiza a página inicial do React."""
    return render(request, 'front/index.html')

def quiz(request):
    """Renderiza a página do quiz."""
    return render(request, 'front/quiz.html')