from task_factory.mutation import mutate_patch,mutation_report
def test_boolean_mutation(): assert len(mutate_patch('+ return True'))==1
def test_score_not_fabricated(): assert mutation_report('no python change')['mutation_score'] is None
