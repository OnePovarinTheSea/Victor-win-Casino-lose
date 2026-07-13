CREATE_POKER = '''CREATE TABLE IF NOT EXISTS poker(
	id  INTEGER PRIMARY KEY,
  	question TEXT,
  	correct_ans TEXT,
  	wrong_ans TEXT)
  	'''
CREATE_VICTOR = '''
    CREATE TABLE IF NOT EXISTS victor(
	id INTEGER PRIMARY KEY,
  	title TEXT)
    '''
CREATE_CASINO = '''
    CREATE TABLE IF NOT EXISTS casino(
	id INTEGER PRIMARY KEY,
  	victor_id INT,
  	poker_id INT,
  	FOREIGN KEY (victor_id) REFERENCES victor(id),
   	FOREIGN KEY (poker_id) REFERENCES poker(id))
   	'''
INSERT_VICTORS = 'INSERT INTO victor (title) VALUES(?)'
VICTORS =[
    ('Кто такой Август?'),
    ('Абра-кадабра')
]

INSERT_POKERS = 'INSERT INTO poker (question,correct_ans,wrong_ans) VALUES (?, ?, ?)'
POKERS = [
    ('Кокококо','ко','коко|кококо|к'),
    ('Сколько хромосом у страуса','80','190|60|100|140'),
    ('Под каким кустом сидел заяц во время дождя?','Под ежевичным','Под мокрым|Под заячим|Под боярышниковым|Под розовым|Под осиновиком'),
    ('Чёрный – белый, горячий – холодный, короткий – длинный','Антонимы','Паронимы|Омонимы|Синонимы|Архаизмы|Датологизмы'),
    ('Сколько крыльев у блохи?','0','1|2|3|4|5'),
    ('Какого размера тихоходка?','1мм','0.1мм|0.5мм|0.8мм|1.2мм|1.6мм')
]


INSERT_CASINOS = 'INSERT INTO casino(victor_id, poker_id) VALUES (?, ?)'

CASINOS = [
    (1,1),
    (2,2),
    (1,3),
    (2,4),
    (1,5),
    (2,6)
]
SELECT = 'SELECT * FROM '
DROP = 'DROP TABLE IF EXISTS '
INSERT = 'INSERT INTO '
PRAGMA = "PRAGMA foreign_keys=on"

NEXT_QUESTION_ID = """
    SELECT casino.id, poker.question, poker.correct_ans, poker.wrong_ans
    FROM poker, casino
    WHERE casino.poker_id = poker.id
    AND casino.id > ? AND casino.victor_id = ?
    ORDER BY casino.id """

CHECK_RIGHT = '''
    SELECT casino.id, poker.question, poker.correct_ans
    FROM question, casino
    WHERE casino.id = ? AND (poker.correct_ans LIKE ?)'''