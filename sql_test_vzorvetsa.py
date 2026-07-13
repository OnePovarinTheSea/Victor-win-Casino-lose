import sqlite3

Q1 = "SELECT COUNT(*) FROM artists"
Q2 = "SELECT COUNT(*) FROM artists where Gender = 'Female'"
Q3 = 'SELECT COUNT(*) FROM artists where "Birth Year" < ?'
Q4 = 'SELECT MIN("Birth Year") FROM artists'
Q5 = 'SELECT name FROM artists where "Birth Year" = ?'

connect = sqlite3.connect('Artists.db')
cursor = connect.cursor()
cursor.execute(Q1)
data = cursor.fetchall()
print(data)
cursor.execute(Q2)
data = cursor.fetchall()
print(data)
cursor.execute(Q3,[1900])
data = cursor.fetchall()
print(data)
cursor.execute(Q4)
data = cursor.fetchall()
print(data)
cursor.execute(Q5,[data[0][0]])
data = cursor.fetchall()
print(data)