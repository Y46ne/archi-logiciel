
tasks = [
{
    'id': 1,
    'title': 'Courses',
    'description': 'Salade, Oignons, Pommes, Clementines',
    'done': True
},
{
    'id': 2,
    'title': 'Apprendre REST',
    'description': 'Apprendre mon cours et comprendre les exemples',
    'done': False
},
{
    'id': 3,
    'title': 'Apprendre Ajax',
    'description': 'Revoir les exemples et ecrire un client REST JS avec Ajax',
    'done': False
}
]
class Question:
    _id_counter = 0

    def __init__(self, enonce):
        self.id = Question._id_counter
        self.enonce = enonce
        Question._id_counter += 1
    
    def getID(self):
        return self.id



class Questionnaires:
    _id_counter = 0

    def __init__(self, name):
        self.id = Questionnaires._id_counter
        self.name = name
        Questionnaires._id_counter += 1
        self.liste_question = list()
    
    def ajouter_question(self,enonce):
        self.liste_question.append(Question(enonce))

    def supprimer_question(self,id):
        for qst in self.liste_question:
            if qst.getID() == id:
                self.liste_question.remove(qst)

    def get_question(self):
        return self.liste_question

    


    
list_questionnaires = []


def creer(name):
    """Crée un questionnaire et l'ajoute à la liste."""
    nouveau = Questionnaires(name)
    list_questionnaires.append(nouveau)
    return nouveau

def get_all():
    """Récupère tous les questionnaires."""
    return list_questionnaires

def get_by_id(search_id):
    """Récupère un questionnaire à partir de son id."""
    for q in list_questionnaires:
        if q.id == search_id:
            return q
    return None

def delete_by_id(search_id):
    """Supprime un questionnaire avec son id."""
    for i, q in enumerate(list_questionnaires):
        if q.id == search_id:
            return list_questionnaires.pop(i)
    return False

def to_json(q):
    """Convertit un questionnaire en dictionnaire."""
    return {'id': q.id, 'name': q.name}



creer("questionnaire1")
creer("questionnaire2")
creer("questionnaire3")
creer("questionnaire4")
creer("questionnaire5")
creer("questionnaire6")
