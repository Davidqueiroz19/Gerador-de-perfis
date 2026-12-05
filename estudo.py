primeiro_nome = 'João'
ultimo_nome = 'Gomes'
nome_completo = primeiro_nome + ' ' + ultimo_nome
endereco = 'Rua 123'
endereco += ', Apartamento 4B'
informacao_idade = 28
informacao_funcionario = nome_completo + ' tem ' + str(informacao_idade) + ' anos de idade '
print(informacao_funcionario)
experiencia_anos = 5
experiencia_info = 'Experiencia: ' + str(experiencia_anos) + ' anos'
print(experiencia_info)
posicao = 'Analista_de_dados'
salario = 75000
cartao_do_funcionario = (f'Informação: {nome_completo} | Idade: {informacao_idade} | Posição: {posicao} | Salário: ${salario}')
print(cartao_do_funcionario)
codigo_funcionario = 'DEV-2026-JD-001'
departamento = codigo_funcionario[0:3]
print(departamento) 
codigo_anos = codigo_funcionario[4:8]
iniciais = codigo_funcionario[9:11]
print(codigo_funcionario,iniciais)
ultimos_tres = codigo_funcionario[-3:]
print(ultimos_tres)
