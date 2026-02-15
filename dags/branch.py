from airflow.sdk import dag,task

# @dag
# def branch():

#     @task
#     def a():
#         return 1

#     @task.branch
#     def b(val:int):
#         if val == 1:
#             return 'c' #we can use a list to run a group of tasks
#         return 'd'

#     @task
#     def c():
#         print('the value is 1')

#     @task
#     def d():
#         print('the value is not 1')

#     val = a()
#     b(val) >> [c(),d()]


# branch()



@dag
def branch():

    @task
    def a():
        return 1

    @task.branch
    def b(val:int):
        if val == 1:
            return 'c' 
        return 'd'

    @task
    def c(val:int):
        print(f'the value is {val}')

    @task
    def d(val:int):
        print(f'the value is {val}')

    val = a()
    b(val) >> [c(val),d(val)]


branch()