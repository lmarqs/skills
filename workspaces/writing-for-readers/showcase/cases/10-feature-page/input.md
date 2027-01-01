# Lista de espera

A lista de espera é implementada na tabela `waitlist_entries`, com os campos `patient_id`, `doctor_id`, `created_at` e `status`. Um job chamado `waitlist_notifier` roda a cada 5 minutos.

Quando uma consulta é cancelada, o sistema envia SMS para o primeiro paciente da lista de espera daquele médico. O paciente tem 30 minutos para responder SIM. Depois de 10 minutos sem resposta, o sistema envia SMS também para o segundo da lista. Quem responder SIM primeiro fica com a vaga. Se ninguém responder em 30 minutos, a vaga volta a aparecer como livre na agenda. O paciente que não respondeu continua na lista de espera, na mesma posição. O paciente que ficou com a vaga sai da lista. O atendente pode incluir um paciente na lista de espera pela tela do paciente, botão "Lista de espera". Um paciente pode estar na lista de espera de no máximo 3 médicos.
