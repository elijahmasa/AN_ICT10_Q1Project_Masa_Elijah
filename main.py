from pyscript import document, display

def create_order(event):
   # Get checkbox elements
   item1 = document.getElementById("item1")
   item2 = document.getElementById("item2")
   item3 = document.getElementById("item3")
   item4 = document.getElementById("item4")
   item5 = document.getElementById("item5")
   total = 0
   
   # Convert checked boolean to int (True = 1, False = 0)
   if item1.checked:
        total += float(item1.value)
   if item2.checked:
        total += float(item2.value)
   if item3.checked:
        total += float(item3.value)
   if item4.checked:  
        total += float(item4.value)
   if item5.checked:
        total += float(item5.value)
 
   customer_name = document.getElementById("customer").value
   customer_address = document.getElementById("address").value
   contact_number = document.getElementById("contact_number").value

   show = document.getElementById("show")

   jawline = (
        f"<strong>Order Summary</strong><br>"
        f"Customer: {customer_name}<br>"
        f"Address: {customer_address}<br>"
        f"Contact: {contact_number}<br><br>"
        f"Total: ₱{total:.2f}"
    )
   if show:
    show.innerHTML =  jawline