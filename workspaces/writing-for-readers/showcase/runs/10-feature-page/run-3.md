# Lista de espera

A lista de espera guarda, em ordem, os pacientes que aguardam uma vaga com um médico. Quando uma consulta é cancelada, o próprio sistema oferece a vaga ao primeiro da lista, por SMS. Mas o primeiro muitas vezes não responde, e a vaga ficava vazia. Por isso, se ele demora, o sistema oferece a mesma vaga também ao segundo.

## Quando uma consulta é cancelada

O primeiro paciente da lista daquele médico recebe o SMS e tem 30 minutos para responder SIM. Se ele não responder em 10 minutos, o segundo também recebe o SMS. A partir daí, a vaga fica com quem responder SIM primeiro, mesmo que seja o segundo.

Se ninguém responder em 30 minutos, a vaga volta a aparecer como livre na agenda.

## Quem sai da lista e quem continua

O paciente que ficou com a vaga sai da lista. Já quem não respondeu continua na mesma posição.

## Incluir um paciente

Na tela do paciente, clique no botão "Lista de espera". Cada paciente pode estar na lista de no máximo 3 médicos.
