import json

def db (op, v=None):
	try: q = json.load(open("q.json"))
	except: q = [ ]
	if op == 'a' : q.append(v); json.dump(q, open("q.json", "w"))
	return q
	
def run():
	s, qs = 0, db ('g')
	for x in qs:
		print (f"\n{x['q']}\n{x['o']}")
		user_answer = input(">")
		if user_answer == x['a']:
			print("correct")
			s +=1
		else:
			print(f"wrong the correct answer is {x['a']}")		
	print(f"Score: {s}/{len(qs)}")
	input("\nPress Enter to return to menu..")

	
while True:
	m = input ("\n1.PLAY!   2.ADD:   3.EXIT\n>")
	if m == '1':run()
	elif m == '2':db('a',{'q':input ("Q:"),'o': input ("OPTIONS:"), 'a':input("ANSWER:")})
	elif m == '3':break      