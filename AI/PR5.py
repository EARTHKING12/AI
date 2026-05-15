# chatbot
import tkinter as tk
def response(user):
	user=user.lower()
	if "hi" in user or "hello" in user or "hey" in user :
		return "Hello..How i help you?????????"

	elif "your name" in user:
		return "My name is Niranjan's Chatbottttttttttt"

	elif "service" in user or "survices" in user:
		return "This privides following services::transport,payment,security,repairing of electronicssssss.."
	
	elif "payment" in user:
		return "we privide UPI support,cash,netbanking etccccccccc"
	
	elif "track" in user or "tracking" in user:
		return "I share u tracking details on number.please share your user_id..In 		short your parcel is arrived in next 2 to 3 dayssssssssssss"

	elif "parcel" in user:
		return "Share your parcel id I give you detailssssssssssss.."
	
	elif "payment problem" in user:
		return "if amount is withdrawed from the account but you not show payment 		completed..your payment refunded sooooooooooooooooooooooooooooooooooooooon"
		 	
	elif "bye" in user or "good bye" in user:
		return "byeeeeee"
	else:
		return "i not understand"
	

def send():
	user_input=entry.get()
	chat_box.insert(tk.END,"Me:"+user_input+"\n")
	bot_reply=response(user_input)
	chat_box.insert(tk.END,"Bot:"+bot_reply+"\n\n")
	entry.delete(0,tk.END)



root=tk.Tk()
root.title("Niranjan's Chatbot")

chat_box=tk.Text(root,height=20,width=50)
chat_box.pack()

entry=tk.Entry(root,width=40)
entry.pack(side=tk.LEFT,padx=5,pady=6)

send_button=tk.Button(root,text="Send",command=send)
send_button.pack(side=tk.LEFT)
tk.mainloop()