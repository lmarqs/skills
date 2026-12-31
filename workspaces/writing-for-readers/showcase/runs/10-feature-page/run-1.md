# Lista de espera

A lista de espera é a fila de pacientes que aguardam uma vaga com um médico. Quando uma consulta é cancelada, o próprio sistema oferece a vaga ao primeiro da fila. Mas o primeiro muitas vezes não responde, e a vaga ficava vazia. Por isso, se ele demora, o sistema oferece a mesma vaga também ao segundo, e fica com ela quem confirmar primeiro.

## Quando uma consulta é cancelada

1. O sistema envia um SMS ao primeiro paciente da lista daquele médico, que tem 30 minutos para responder SIM.
2. Depois de 10 minutos sem resposta, o sistema envia um SMS também ao segundo. O primeiro ainda pode responder, mas agora os dois concorrem à vaga.
3. O primeiro SIM que chegar garante a vaga.

Se ninguém responder em 30 minutos, a vaga volta a aparecer como livre na agenda.

## Quem sai e quem continua na lista

O paciente que ficou com a vaga sai da lista. Quem não respondeu continua nela, na mesma posição.

## Como incluir um paciente

Na tela do paciente, clique no botão "Lista de espera". Cada paciente pode estar na lista de no máximo 3 médicos.
