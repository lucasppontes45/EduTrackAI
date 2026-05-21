import sys
import json
from datetime import datetime, timezone

def find_overdue_subjects(subjects_with_tasks):
    """
    Identifica disciplinas que contêm tarefas atrasadas.

    Args:
        subjects_with_tasks (list): Uma lista de disciplinas, cada uma contendo
                                    uma lista de suas tarefas em 'academic_tasks'.

    Returns:
        list: Uma lista de IDs de disciplinas que têm pelo menos uma tarefa atrasada.
    """
    overdue_subject_ids = set()
    today = datetime.now(timezone.utc).date()

    for subject in subjects_with_tasks:
        if 'academic_tasks' not in subject:
            continue
        
        for task in subject['academic_tasks']:
            # A data vem como timestamp em milissegundos do Xano, convertemos para data.
            due_date_ts = task.get('due_date')
            if due_date_ts and task.get('status') != 'Concluído':
                due_date = datetime.fromtimestamp(due_date_ts / 1000, tz=timezone.utc).date()
                if due_date < today:
                    overdue_subject_ids.add(subject['id'])
                    break # Otimização: basta uma tarefa atrasada para marcar a disciplina.
    
    return list(overdue_subject_ids)

if __name__ == "__main__":
    input_data = json.loads(sys.stdin.read())
    result_ids = find_overdue_subjects(input_data)
    print(json.dumps(result_ids))