plan=["check_menu","make_bill","DONE"]
for step in range(3):
    action=plan[step]
    if action =="DONE":
        print(f"finished at step {step+1}")
        break
        

