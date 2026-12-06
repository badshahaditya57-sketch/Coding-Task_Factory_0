from task_factory.llm import create_provider
def test_mock_provider(): assert create_provider({'llm':{'provider':'mock'},'pipeline':{}},True).complete('','candidate')
