# Primeiro Código Python
print("Olá, Mundo!")

# Variável
mensagem = "Hello, Python!"
print(mensagem)
# Toda variavel armazena um valor, que é uma informação associada a essa variavel, nesse caso o valor é "Hello, Python!"
# Nomeando variáveis
# As variáveis devem começar com uma letra ou um sublinhado (_), e podem conter letras, números e sublinhados.
# Evitando eros de sintaxe
# Variáveis não podem começar com um número e não podem conter espaços.
# Exemplo de variáveis válidas

# String
# Tudo que está entre aspas é considerado uma string, ou seja, uma sequência de caracteres.
#  "This is a string" é uma string, e 'This is also a string' também é uma string.
nome = "Alice"
sobrenome = 'Smith'
print(nome)  # Output: Alice
print(sobrenome)  # Output: Smith
# String é um tipo de dado que representa texto. Ela pode ser delimitada por aspas simples (' ') ou aspas duplas (" "). As strings podem conter letras, números, espaços e outros caracteres. Elas são usadas para armazenar e manipular texto em um programa.

# Mudando letra maiuscula para minuscula
nome = "ada lovelace"
print(nome.title())  # Output: Ada Lovelace
# Mudando letra maiuscula para minuscula
nome = "Ada Lovelace"
print(nome.lower())  # Output: ada lovelace
# Mudando letra minuscula para maiuscula
nome = "ada lovelace"
print(nome.upper())  # Output: ADA LOVELACE
# O método title() converte a primeira letra de cada palavra para maiúscula, enquanto o método lower() converte todas as letras para minúscula e o método upper() converte todas as letras para maiúscula. Esses métodos são úteis para formatar strings de acordo com as necessidades do programa.

# Combinando ou concatenando strings
# muitas vezes, será necessário combinar ou concatenar strings para criar mensagens mais complexas. Em Python, isso pode ser feito usando o operador de adição (+) ou usando f-strings para uma formatação mais elegante.
# Usando o operador de adição (+)
primeiro_nome = "ada"
sobrenome = "lovelace"
nome_completo = primeiro_nome + " " + sobrenome
print(nome_completo)  # Output: ada lovelace
# Usando f-strings
primeiro_nome = "ada"
sobrenome = "lovelace"
nome_completo = f"{primeiro_nome} {sobrenome}"
print(nome_completo)  # Output: ada lovelace
# A concatenação de strings é uma técnica fundamental para criar mensagens personalizadas e dinâmicas em programas. O operador de adição (+) é uma maneira simples de combinar strings, enquanto as f-strings oferecem uma sintaxe mais clara e legível para incorporar variáveis diretamente dentro de strings sem a necessidade de usar o operador de adição. Ambas as abordagens são amplamente utilizadas em Python para manipular e formatar texto de maneira eficiente.
# Podemos usar concatenação para criar mensagens personalizadas, como saudações ou descrições. Por exemplo:
nome = "ada"
sobrenome = "lovelace"
mensagem =  nome + " " + sobrenome + " " + sobrenome
mensagem =  "Helo, " + nome.title() + " " + sobrenome.title() + "!"
print(mensagem)  # Output: Hello, Ada Lovelace!
# Neste exemplo, criamos uma mensagem personalizada usando concatenação para combinar o nome e sobrenome, e também usamos o método title() para formatar as letras corretamente. A mensagem resultante é "Hello, Ada Lovelace!", que é uma saudação personalizada para a pessoa com o nome "ada lovelace". A concatenação de strings é uma técnica poderosa para criar mensagens dinâmicas e 
# personalizadas em programas Python, permitindo que você combine texto e variáveis de maneira eficiente para criar saudações, descrições e outras mensagens personalizadas. 

# Acrescentando tabulações e quebras de linha
# Em Python, você pode usar caracteres de escape para adicionar tabulações e quebras de linha em suas strings. O caractere de escape para uma tabulação é \t, e para uma quebra de linha é \n. Esses caracteres permitem que você formate suas strings de maneira mais legível e organizada.
# Exemplo de uso de tabulações e quebras de linha
print("Nome:\tAda Lovelace\nSobrenome:\tSmith")
# Output:
# Nome:    Ada Lovelace
# Sobrenome:    Smith
# Neste exemplo, usamos \t para adicionar uma tabulação entre "Nome:" e "Ada Lovelace", e entre "Sobrenome:" e "Smith". Também usamos \n para criar uma quebra de linha entre as duas linhas de texto. O resultado é uma saída formatada que torna as informações mais claras e organizadas. O uso de caracteres de escape como \t e \n é essencial para controlar a formatação de strings em Python, 
# permitindo que você crie saídas mais legíveis e estruturadas. 
# Para acrescentar uma tabulação, basta usar \t onde você deseja que a tabulação ocorra. Para adicionar uma quebra de linha, use \n onde você deseja que a nova linha comece. Esses caracteres de escape são interpretados pelo Python como instruções para formatar a string de acordo com suas necessidades, tornando suas saídas mais organizadas e fáceis de ler.
print("Linguagens:\nPython\nC\nJavaScript")
# Output:
# Linguagens:
# Python
# C
# JavaScript
# Neste exemplo, usamos \n para criar quebras de linha entre cada linguagem de programação listada. O resultado é uma saída organizada que apresenta cada linguagem em uma linha separada, tornando a
# informação mais clara e fácil de ler. O uso de \n é fundamental para criar saídas formatadas em Python, permitindo que você controle a estrutura do texto e apresente informações de maneira mais legível.

# Tembém é possível usar múltiplas tabulações e quebras de linha para criar uma formatação mais complexa. Por exemplo:
print("Linguagens:\n\tPython\n\tC\n\tJavaScript")
# Output:
# Linguagens:
#     Python
#     C
#     JavaScript
# Neste exemplo, usamos \n para criar quebras de linha entre cada linguagem de programação e \t para adicionar uma tabulação antes de cada linguagem. O resultado é uma saída formatada que apresenta as linguagens de programação de maneira organizada e fácil de ler, com cada linguagem em uma linha
# separada e com uma tabulação para destacar cada item da lista. O uso combinado de \n e \t permite que você crie saídas mais estruturadas e visualmente agradáveis em Python, facilitando a leitura e compreensão das informações apresentadas.

# Evitando erros de sintaxe

# Ao trabalhar com strings em Python, é importante evitar erros de sintaxe, como esquecer de
fechar as aspas ou usar aspas de forma inconsistente. Certifique-se de que cada string seja delimitada por aspas correspondentes e que todas as aspas sejam fechadas corretamente para evitar erros de sintaxe.
# Exemplo de erro de sintaxe
# mensagem = "Hello, World!  # Esqueci de fechar as aspas
# print(mensagem)
# Neste exemplo, o código resultará em um erro de sintaxe porque a string "Hello, World! não foi fechada corretamente com aspas. Para corrigir esse erro, certifique

mensagem = "One of Python's streengthis is its diverse community."
print(mensagem)
# Neste exemplo, usamos aspas duplas para delimitar a string, o que permite incluir uma apóstrofe (') dentro da string sem causar um erro de sintaxe. Se tivéssemos usado aspas simples para delimitar a string, teríamos que escapar a apóstrofe usando uma barra invertida (\) para evitar um erro de sintaxe. O uso consistente de aspas e a atenção aos detalhes ao trabalhar com strings são essenciais para evitar erros de sintaxe em Python.

