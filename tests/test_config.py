from task_factory.config import load_config
def test_click_target():
 c=load_config(); assert c['repo']['url']=='https://github.com/pallets/click.git'; assert c['pipeline']['tasks']==5
