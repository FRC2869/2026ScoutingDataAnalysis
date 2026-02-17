#This is a work in progress!

#code from last year's data analysis app was taken and edited to be optimized for this year's match scouting

import pandas as pd
import customtkinter

customtkinter.set_appearance_mode("dark")
customtkinter.set_default_color_theme("dark-blue")
root = customtkinter.CTk()
root.geometry("1500x600")
root.title("Data Analysis App for 2026")

back_button = None
def create_back_button(page):
    global back_button
    back_button = customtkinter.CTkButton(page, text="Go Back", command=lambda: switch_page(frame))
    back_button.pack()

def switch_page(page):
    global back_button
    # Hide all frames
    for frame in pages:
        frame.pack_forget()
    # Pack the selected page
    page.pack(fill="both", expand=True)
    # Repack the back button only on page1
    if page == page1 or page == page2:
        back_button.pack()

frame = customtkinter.CTkFrame(root)
frame.pack(pady=20, padx=60, fill="both", expand=True)

page1 = customtkinter.CTkFrame(root)
page1.pack(fill="both", expand=True)

page2 = customtkinter.CTkFrame(root)
page2.pack(fill="both", expand=True)

page3 = customtkinter.CTkFrame(root)
page3.pack(fill="both", expand=True)

back_button = customtkinter.CTkButton(page1, text= "Go Back", command = lambda:switch_page(frame))
back_button.pack()

back_button2 = customtkinter.CTkButton(page2, text= "Go Back", command = lambda:switch_page(frame))
back_button2.pack()

back_button3 = customtkinter.CTkButton(page3, text= "Go Back", command = lambda:switch_page(frame))
back_button3.pack()

pick_list_button = customtkinter.CTkButton(frame, text= "Pick List", command = lambda:switch_page(page2))
pick_list_button.pack()
pick_list_button.place(x=1225, y= 20)

individual_stats_button = customtkinter.CTkButton(frame, text= "Ind. Stats", command = lambda:switch_page(page3))
individual_stats_button.pack()
individual_stats_button.place(x=1225, y= 55)


pages = [frame,page1, page2, page3]

#CSV file
df = pd.read_csv("data.csv")

#makes a set of the numbers of all the teams in the event
team = set(df['team'])

#auton data analysis
def avg_fuel_auton(teamed):
    teaminstances = df[(df['team'] == teamed)]
    pts = teamsinstances['fuel in auton'].sum()
    return (pts/len(teaminstances))
def avg_passes_nz_auton(teamed):
    teaminstances = df[(df['team'] == teamed)]
    total = teaminstances['pass from neutral zone in auton'].sum()
    return (total/len(teaminstances))
def avg_depot_auton(teamed):
    teaminstances = df[(df['team'] == teamed)]
    pts = teaminstances['depot auton'].sum()
    return (pts/len(teaminstances))
def avg_outpost_auton(teamed):
    teaminstances = df[(df['team'] == teamed)]
    pts = teaminstances['outpost auton'].sum()
    return (pts/len(teaminstances))
def avg_nz_pickup(teamed):
    teaminstances = df[(df['team'] == teamed)]
    pts = teaminstances['neutral zone pickup'].sum()
    return (pts/len(teaminstances))
def avg_climb_auton(teamed):
    teaminstances = df[(df['team'] == teamed)]
    climbs = teaminstances['climb in auton (L1)']
    pts = 0
    for climb in climbs:
        if climb == 'c':
            pts += 15
    return (pts/len(teaminstances))


#teleop data analysis 
def avg_fuel_teleop(teamed):
    teaminstances = df[(df['team'] == teamed)]
    pts = teaminstances['fuel in teleop'].sum()
    return (pts/len(teaminstances))
def avg_passes_nz_teleop(teamed):
    teaminstances = df[(df['team'] == teamed)]
    pts = teaminstances['pass from neutral zone in teleop'].sum()
    return (pts/len(teaminstances))
def avg_passes_opp_zone(teamed):
    teaminstances = df[(df['team'] == teamed)]
    pts = teaminstances['pass from opp zone'].sum()
    return (pts/len(teaminstances))
def avg_depot_teleop(teamed):
    teaminstances = df[(df['team'] == teamed)]
    pts = teaminstances['depot in teleop'].sum()
    return (pts/len(teaminstances))
def avg_outpost_teleop(teamed):
    teaminstances = df[(df['team'] == teamed)]
    pts = teaminstances['outpost in teleop'].sum()
    return (pts/len(teaminstances))
def avg_floor(teamed):
    teaminstances = df[(df['team'] == teamed)]
    pts = teaminstances['floor'].sum()
    return (pts/len(teaminstances))
def avg_climb_teleop(teamed):
    teaminstances = df[(df['team'] == teamed)]
    climbs = teaminstances['climb']
    pts = 0
    for climb in climbs:
        if climb == 1:
            pts += 10
        elif climb == 2:
            pts += 20
        elif climb == 3:
            pts += 30
    return (pts/len(teaminstances))

#miscellaneous data analysis 
def avg_driver_skill(teamed):
    teaminstances = df[(df['team'] == teamed)]
    total = teaminstances['driver skill'].sum()
    return (total/len(teaminstances))
def avg_defense(teamed):
    teaminstances = df[(df['team'] == teamed)]
    total = teaminstances['defense'].sum()
    return (total/len(teaminstances))
def avg_speed_rating(teamed):
    teaminstances = df[(df['team'] == teamed)]
    total = teaminstances['speed'].sum()
    return (total/len(teaminstances))
def deaths(teamed):
    teaminstances = df[(df['team'] == teamed)]
    total = teaminstances['immobalized'].sum()
    return f"immbobalized in {total}/{len(teaminstances)} matches ({total/len(teaminstances) * 100}% risk)"
def tippyness(teamed):
    teaminstances = df[(df['team'] == teamed)]
    total = teaminstances['tippy'].sum()
    return f"tippy in {total}/{len(teaminstances)} matches ({total/len(teaminstances) * 100}% risk)"
def avg_fuel_percentage(teamed):
    teaminstances = df[(df['team'] == teamed)]
    total = teaminstances['fuel %'].sum()
    return (total/len(teaminstances))
def was_defended(teamed):
    teaminstances = df[(df['team'] == teamed)]
    total = teaminstances['was defended'].sum()
    return f"was defended in {total}/{len(teaminstances)} matches ({total/len(teaminstances) * 100}% of matches)"
def many_penalties(teamed): 
    teaminstances = df[(df['team'] == teamed)]
    total = teaminstances['penalties?'].sum()
    return f"had excessive penalties in {total}/{len(teaminstances)} matches ({total/len(teaminstances) * 100}% of matches)"
def all_comments(teamed): #returns a dictionary with all team comments for every match
    comments_matches = {}
    teaminstances = df[(df['team'] == teamed)]
    for i in teaminstances.index:
        key = teaminstances[i, 'match number']
        value = teaminstances[i, 'comment']
        comments_matches[key] = value
    return comment_matches

def pickList(teams):
    global pick_score
    global pick_scores
    pick_scores = {}

    for team in teams:
        # Calculate the pick score
        pick_score = avg_fuel_auton(team) + avg_climb_auton(team) + avg_fuel_teleop(team) + avg_climb_teleop(team)
        pick_scores[team] = pick_score

    sorted_teams = sorted(teams, key=lambda team: pick_scores[team], reverse=True)
    
    # Return a list of tuples containing team number and pick score, sorted by pick score
    sorted_teams_with_pick_scores = [(team, pick_scores[team]) for team in sorted_teams]
    return sorted_teams_with_pick_scores

def display_pick_list(kind, team_nums):
    # Get the top teams with their pick scores
    if kind == 1:
        top_teams = [pickList(team_nums)[0:int(len(pickList(team_nums))/2 + 1)]]
        # Create a string to display in the label
        label_text = "Top Teams with Highest First Pick Scores:\n\n"
        for i, (team, pick_score) in enumerate(top_teams, 1):
            label_text += f"{i}. Team {team}: Pick Score {pick_score}\n"
        
        # Create and configure the label
        lb13 = customtkinter.CTkLabel(page2, text=label_text, font=('Bold', 20))
        lb13.pack()
        lb13.place(x=50, y=100)
    elif kind == 2:
        top_teams = [pickList(team_nums)[int(len(pickList(team_nums)/2 + 1)):]]
        # Create a string to display in the label
        label_text = "Top Teams with Highest Second Pick Scores:\n\n"
        for i, (team, pick_score) in enumerate(top_teams, 1):
            label_text += f"{i}. Team {team}: Pick Score {pick_score}\n"
        
        # Create and configure the label
        lb13 = customtkinter.CTkLabel(page2, text=label_text, font=('Bold', 20))
        lb13.pack()
        lb13.place(x=450, y=100)        
display_pick_list(1)
display_pick_list(2)


root.mainloop()