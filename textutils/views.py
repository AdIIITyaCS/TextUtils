# I have created this file views.py - Aditya
from django.http import HttpResponse
# def index(request):
#     return HttpResponse('''<h1>Django Playlist</h1>
#                         <a href="https://www.youtube.com/watch?v=AepgWsROO4k&list=PLu0W_9lII9ah7DDtYtflgwMwpT3xmjXY9&index=7 "> DJANGO PROJECT SERIES BY CODEWITHHARRY </a>''')
# def about(request):
#     return HttpResponse('''<h1>About Me</h1> 
#                         <a href="https://drive.google.com/file/d/1y6uL0h4E4U-QL90jVHYE-yo33xd-TUUQ/view?usp=sharing">THIS IS MY RESUME</a>''')
# def contact(request):
#     return HttpResponse('Contact Hello')
# def tag(request):
#     return HttpResponse('<h1> Hello </h1>')

from django.shortcuts import render
from django.http import HttpResponse

# Create your views here.
def index(request):
    # return HttpResponse('''<h1>Home</h1> 
    #                     <a href="http://127.0.0.1:8000/removepunc">removepunc</a>
    #                     <a href="http://127.0.0.1:8000/capitalizefirst">Go To Capitalizefirst</a>
    #                     <a href="http://127.0.0.1:8000/newlineremove">Go To Newlineremove</a>
    #                     <a href="http://127.0.0.1:8000/spaceremove">Go To Spaceremove</a>
    #                     <a href="http://127.0.0.1:8000/charcount">Go To Charcount</a>''')
  
    return render(request,'index.html')
def ex1(request):
    return HttpResponse('''<h1>NAVIGATION BAR</h1> 
                    <a href="https://gemini.google.com/app?hl=en-IN">USE FREE GEMINI HURRAY!!!!!!!!</a>
                      <br>

                    <a href="https://www.geeksforgeeks.org/user/adityavis9x8s/">GFG PROFILE</a>
                        <br>
                    <a href="https://github.com/AdIIITyaCS">GIT PROFILE</a>
                        <br>
                    <a href="https://www.youtube.com/">YOUTUBE FREE SUBSCRIPTION</a>''')


def analyze(request):
    # Get the text
    djtext = request.POST.get('text', 'default')
    original_text = djtext  # Store original text for comparison
    
    # Get checkbox values
    removepunc = request.POST.get('removepunc', 'off')
    fullcaps = request.POST.get('fullcaps', 'off')
    removenewline = request.POST.get('removenewline', 'off')
    removespace = request.POST.get('removespace', 'off')
    
    # Start with original text
    analyzed = djtext
    purpose_list = []
    
    # Process all operations in sequence
    if removepunc == 'on':
        punctuations = '''!()-[]{}:;'"\,<>./?@#$%^&*_~''' 
        temp_analyzed = ""
        for char in analyzed:
            if char not in punctuations:
                temp_analyzed = temp_analyzed + char
        analyzed = temp_analyzed
        # If result is empty, add a message
        if not analyzed.strip():
            analyzed = "(All punctuation removed - no text remains)"
        purpose_list.append("Removed Punctuation")
    
    if fullcaps == 'on':
        analyzed = analyzed.upper()
        purpose_list.append("Changed to Uppercase")
    
    if removenewline == 'on':
        temp_analyzed = ""
        for char in analyzed:
            if char != '\n' and char != '\r':
                temp_analyzed = temp_analyzed + char
        analyzed = temp_analyzed
        purpose_list.append("Removed New Lines")
    
    if removespace == 'on':
        temp_analyzed = ""
        for index, char in enumerate(analyzed):
            # Safely handle consecutive spaces
            if index == len(analyzed) - 1 or not(analyzed[index] == ' ' and analyzed[index + 1] == ' '):
                temp_analyzed = temp_analyzed + char
        analyzed = temp_analyzed
        purpose_list.append("Removed Extra Spaces")
    
    # Check if any operation was performed
    if not purpose_list:
        purpose_list.append("No operations selected")
    
    # Create a combined purpose string
    purpose = " | ".join(purpose_list)
    
    # Check if result is empty after all operations
    if not analyzed.strip() and original_text.strip():
        analyzed = "(All content was removed by the selected operations)"
    
    # Send the result to the template
    params = {
        'purpose': purpose,
        'analysed_text': analyzed,  # Using 'analysed_text' to match template (British spelling)
        'original_text': original_text
    }
    
    # Debug print to console to verify data
    print(f"DEBUG - Purpose: {purpose}")
    print(f"DEBUG - Original length: {len(original_text)}")
    print(f"DEBUG - Analyzed length: {len(analyzed)}")
    print(f"DEBUG - Analyzed text: '{analyzed}'")
    
    return render(request, 'analyze.html', params)

def about(request):
    return render(request,'about.html')
    
def contact(request):
    if request.method == 'POST':
        # Get form data
        name = request.POST.get('name', '')
        email = request.POST.get('email', '')
        message = request.POST.get('message', '')
        
        # Basic validation
        if name and email and message:
            # For now, we'll just show a success message
            # In a real application, you might save to database or send email
            success_message = f"Thank you {name}! Your message has been received. We'll get back to you at {email}."
            return render(request, 'contact.html', {
                'success_message': success_message,
                'name': name,
                'email': email,
                'message': message
            })
        else:
            error_message = "Please fill in all required fields."
            return render(request, 'contact.html', {
                'error_message': error_message,
                'name': name,
                'email': email,
                'message': message
            })
    
    return render(request, 'contact.html')




# def removepunc(request):
#     #get the text
#     djtext=request.GET.get('text','default')
#     print(djtext)
#     #analyze the text 
#     return HttpResponse('''<h1>Removed Punctuation Page</h1> <a href="/">Back to Home</a>''')

# def capitalizefirst(request):
#     return HttpResponse('''<h1>Capitalize First Page</h1> <a href="/">Back to Home</a>''')

# def newlineremove(request):
#     return HttpResponse('''<h1>New Line Remover Page</h1> <a href="/">Back to Home</a>''')

# def spaceremove(request):
#     return HttpResponse('''<h1>Space Remover Page</h1> <a href="/">Back to Home</a>''')

# def charcount(request):
#     return HttpResponse('''<h1>Character Counter Page</h1> <a href="/">Back to Home</a>''')