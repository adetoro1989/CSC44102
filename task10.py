subj = ['I', 'You']
verb = ['Hate', 'Love']
obj = ['Darts', 'Rugby', 'Basketball']

def task10():
    for i in subj:
        for j in verb:
            for k in obj:
                print("%s %s %s." % (i, j.lower(), k.lower()))

task10()