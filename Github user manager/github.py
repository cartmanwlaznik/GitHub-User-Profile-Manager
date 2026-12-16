import requests
import json
from rich import print
from rich.panel import Panel
from rich.console import Console
console = Console()
import os

try:
 with open('github_stats.json.txt', 'r') as file:
    github = json.load(file)
except (FileNotFoundError, json.JSONDecodeError):
  github = {}
  with open('github_stats.json.txt', 'w') as file:
   file.write(json.dumps({}))




def wait():
  print('\n[bright_cyan]Press enter to return to the main menu.[/bright_cyan]\n')
  input()

def clear():
  os.system('cls' if os.name == 'nt' else 'clear')

def validinput(prompt, data_type=str, allow_none=False):
    while True:
        console.print(prompt, end='')
        choice = input()


        if allow_none and choice == '':
            return None
        try:
            return data_type(choice)
        except ValueError:
            print('[red]Invalid choice, please try again[/red]')
            continue

def save():
    with open('github_stats.json.txt', 'w') as file:
        json.dump(github, file, indent=4)

def continuing():
  while True:
   choice = validinput('[red]User not found, continue?[/red] Type yes or no. ', str).lower()

   if choice in ('yes', 'y'):
    return False
   elif choice in ('no', 'n'):
    return True
   else:
    print(f'[bright_red]Error! Please enter yes or no[/bright_red]')

def add():
  while True:
    print(Panel('[#67E8F9]Add a GitHub profile[/#67E8F9] \n*Type [light_salmon1]"back"[/light_salmon1] to cancel at any time*'))
    username = validinput('[bold yellow]What is the username?[/bold yellow] ', str)
    if username == 'back':
      return
    url = f'https://api.github.com/users/{username}'
    try:
     response = requests.get(url, timeout=10)
     response.raise_for_status()
     data = response.json()
    except requests.exceptions.HTTPError as err:
     status = err.response.status_code
     if status == 404:
      print(f'{username} [red]could not be found on GitHub, check the spelling and try again.[/red]')
     elif status in (403, 429):
       print("[red]GitHub's rate limit has been reached, please try again later.[/red]")
     else:
       print(f'[red]Unknown HTTP error occurred:[/red] {err}')
     wait()
     return
    except requests.exceptions.Timeout:
      print('[red]The request timed out![/red]')
      wait()
      return
    except requests.exceptions.ConnectionError:
     print('[red]Failed to connect. Please check your internet connection![/red]')
     wait()
     return
    if username in github:
      print('[red]User already exists![/red]')
      while True:
       check = validinput('[bright_red]Would you like to overwrite the existing user?[/bright_red] - Type yes or no.')
       if check in ('y', 'yes'):
        del github[username]
        break
       elif check in ('n', 'no', 'back'):
        return
       else:
         print('[red]Invalid option. Please enter yes or no[/red]')
    identification = data["id"]
    followers = data["followers"]
    email = data["email"]
    company = data["company"]
    bio = data["bio"]
    

    github[username] = {
        "identification": identification,
        "followers": followers,
        "email": email,
        "company": company,
        "bio": bio
    }
    save()
    print(f'[chartreuse1]Successfully added[/chartreuse1] {username}')
    wait()
    break


def view():
 while True:
   print(Panel('[#67E8F9]View a profile[/#67E8F9] \n*Type [light_salmon1]"back"[/light_salmon1] to cancel at any time*'))
   viewing = validinput("[bold yellow]What user would you like to view? Enter 'all' to view everyone[/bold yellow] ", str)
   if viewing == 'back':
     return
   elif viewing.lower() == 'all':
     for username, user_data in github.items():
      print(Panel(f"""[cyan]Viewing {username}[/cyan]
[bold white]ID: [/bold white][#D8B4FE]{user_data['identification']}[/#D8B4FE]
[bold white]Followers: [/bold white][#D8B4FE]{user_data['followers']}[/#D8B4FE]
[bold white]Email: [/bold white][#D8B4FE]{user_data['email']}[/#D8B4FE]
[bold white]Company: [/bold white][#D8B4FE]{user_data['company']}[/#D8B4FE]
[bold white]Bio: [/bold white][#D8B4FE]{user_data['bio']}[/#D8B4FE]"""))

     wait()
     break
   elif viewing in github:
      user = github[viewing]
      print(Panel(f"""[cyan]Profile of {viewing}[/cyan]
[bold white]ID: [/bold white][#D8B4FE]{user['identification']}[/#D8B4FE]
[bold white]Followers: [/bold white][#D8B4FE]{user['followers']}[/#D8B4FE]
[bold white]Email: [/bold white][#D8B4FE]{user['email']}[/#D8B4FE]
[bold white]Company: [/bold white][#D8B4FE]{user['company']}[/#D8B4FE]
[bold white]Bio: [/bold white][#D8B4FE]{user['bio']}[/#D8B4FE]"""))
      wait()
      break
   else:
      print('[red]Not a valid result, please try again![/red]')
      continue

def change():
 while True:
    print(Panel('[#67E8F9]Change a Saved Profile[/#67E8F9] \n*Type [light_salmon1]"back"[/light_salmon1] to cancel at any time*'))
    changing2 = validinput('[bold yellow]Which user would you like to change?[/bold yellow] ', str)
    if changing2 == 'back':
      return
    elif changing2 in github:
      user = github[changing2]
      while True:
       print(f'[cyan]Now editing {changing2}[/cyan]')
       print(Panel(f"""[#94A3B8]What would you like to change about {changing2}?[/#94A3B8]
[bold white]id[/bold white] - [#D8B4FE]User ID[/#D8B4FE]
[bold white]followers[/bold white] - [#D8B4FE]Follower count[/#D8B4FE]
[bold white]email[/bold white] - [#D8B4FE]Email address[/#D8B4FE]
[bold white]company[/bold white] - [#D8B4FE]Company name[/#D8B4FE]
[bold white]bio[/bold white] - [#D8B4FE]Profile bio[/#D8B4FE]"""))
       changing = validinput('[bold yellow]Please type an option from above.[/bold yellow] ', str).lower()
       if changing == 'back':
         return
       elif changing not in ('id', 'followers', 'identification', 'email', 'bio', 'company'):
        print('[red]Invalid field name, please try again![/red]')
        continue
       break
      if changing.lower() in ('id', 'identification'):
       changing = 'identification'
      current = user[changing]
      changing3 = validinput(f'[bold yellow]The current {changing} is {current}. What would you like to change it to?[/bold yellow] ', str)
      if changing3 == 'back':
        return
      github[changing2][changing] = changing3
      save()
      print(f'[chartreuse1]Successfully updated the {changing} of {changing2}[/chartreuse1]')
      wait()
      break
      
    else:
      if continuing():
       break
      else:
       continue

def remove():
   while True:
    print(Panel('[#67E8F9]Remove a Saved Profile[/#67E8F9] \n*Type [light_salmon1]"back"[/light_salmon1] to cancel at any time*'))
    changing3 = validinput('[bold yellow]What user would you like to remove?[/bold yellow] ', str)
    if changing3 == 'back':
      return
    if changing3 in github:
     del github[changing3]
     print(f'[chartreuse1]Successfully deleted {changing3}[/chartreuse1]')
     save()
     wait()
     break
    else:
     if continuing():
       break
     else:
       continue
       
def listing():
  if not github:
          print('[red]No users currently saved![/red]')
          wait()
          return
  print('[cyan]All saved users:[/cyan] ')
  
  for user in github:
       print(f'[bold white]{user}[/bold white]')
  wait()
    

while True:

  clear()
  print(Panel("""[#67E8F9]GitHub Profile Manager[/#67E8F9]
[bold white]view[/bold white] - [#C4B5FD]View a profile[/#C4B5FD]
[bold white]change[/bold white] - [#C4B5FD]Edit a profile[/#C4B5FD]
[bold white]remove[/bold white] - [#C4B5FD]Delete a profile[/#C4B5FD]
[bold white]add[/bold white] - [#C4B5FD]Add a profile[/#C4B5FD]
[bold white]list[/bold white] - [#C4B5FD]Views only usernames[/#C4B5FD]
[bold white]exit[/bold white] - [#C4B5FD]Exits the program[/#C4B5FD]"""))
  choice = validinput('[bold yellow]Please type an option from above.[/bold yellow] ', str)
  if choice.lower() == 'add':
    add()
  elif choice.lower() == 'view':
    view()
  elif choice.lower() == 'change':
    change()
  elif choice.lower() == 'list':
    listing()
  elif choice.lower() == 'remove':
    remove()
  elif choice.lower() == 'exit':
    print('[chartreuse1]Okay now exiting![/chartreuse1]')
    break
  else:
    print('[red]Invalid choice![/red]')
    wait()