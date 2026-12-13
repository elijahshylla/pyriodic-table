from tkinter import * #importing all required widgets from tkinter
from tkinter import messagebox as mb #importing the messagebox widget
#from tkinter.tix import * #for the Balloon widget
from periodic_table import * #importing all required variables and functions from self-coded module
import pickle #for binary files


class GUI_table: #gui periodic table class
    groups = 18
    periods = 7
    colour_code = {'Alkali Metal' : ('#F2C416', '#F5E749') , 'Alkaline Earth Metal' : ('#E77E27', '#F99F58'), 'Transition Metal' : ('#2281BC','#5594DF') , #colour code for each element based on type
             'Non-metal' : ('#D91B5C','#F94E8E'), 'Halogen' : ('#4CA5CF','#7FC8EF'), 'Noble Gas' : ('#965BA5','#998DC8') , 'Metal' : ('#2D3F52','#5F6F85') , #two colours to make buttons flash when mouse is hovered
             'Metalloid' : ('#808D8F','#939F9F'), 'Lanthanide': ('#EA4C3C','#FC7E6E'), 'Actinide': ('#4FB848','#7FD979') , 'Special': ('#17A79D', '#49C99F')} 
    frame_bg = '#C6CBCC'
    def __init__(self): #main gui construction init function
        self.root = Tk() #calling the window
        self.root.geometry('1400x1100') #setting size of window
        self.root.title('Interactive Periodic Table - Elijah Shylla') #set title of window
        self.root.state('zoomed') #setting window state to maximize upon opening
        self.title = Label(self.root, text = 'Interactive Periodic Table of Elements', fg = '#0C55A6', font = ('eras bold itc', 16, 'bold', 'underline')).pack(side = 'top', pady = 2) #introduction label
        self.top_frame = Frame(self.root) #creating a top frame for designing
        self.top_frame.pack(side = 'top') #positioning side of frame
        self.main_frame = Frame(self.root, bg = self.frame_bg) #main frame for periodic table
        self.main_frame.pack(side = 'top', pady = 4, ipady = 10) #positioning main frame
        self.period_frame = Frame(self.main_frame, bg = self.frame_bg) #frame for period label
        self.period_frame.grid(row = 4, column = 19, rowspan = 3, padx = 10) #placing frame at right side
        self.bottom_frame = Frame(self.root) #bottom frame
        self.bottom_frame.pack(side = 'top', pady = 4) #positioning
        self.group_label = Label(self.main_frame, text = 'Group', font = ('helvetica', 14, 'bold'), fg = '#2D3F52', bg = self.frame_bg).grid(row = 0, column = 9, columnspan = 2) #'Group' label
        self.period_label = Label(self.main_frame, text = 'Period', font = ('helvetica', 14, 'bold'), fg = '#2D3F52', bg = self.frame_bg).grid(row = 5, column = 19, rowspan = 2) #'Period' label
        self.element_buttons = {} #dictionary to store each element button
        for g in range(1,self.groups + 1): #group number labels
            self.group = Label(self.main_frame, text = g, font = ('helvetica', 14), bg = self.frame_bg, fg = '#2D3F52').grid(row = 1, column = g, padx = 10, pady = 10,)

        for p in range(2 ,self.periods +2): #period number labels
            self.period = Label(self.main_frame, text = p - 1, font = ('helvetica', 14), bg = self.frame_bg, fg = '#2D3F52').grid(row = p, column = 0, padx = 10, pady = 10)

        Label(self.main_frame, bg = self.frame_bg).grid(row = 9, column = 0, pady = 2) #hidden label for lanthanoids section spacing
        r = 2
        c = 2
        colspan = 3
        for label, col in self.colour_code.items(): #to create all the colour codes
            cd=Entry(self.main_frame, disabledbackground = col[0], width = 3, state = 'disabled')
            cd.grid(row = r, column = c, ipady = 2, columnspan = 3)
            if len(str(label)) > 18:
                colspan = 4
            else:
                colspan = 3
            l = Label(self.main_frame, fg = '#2D3F52', bg = self.frame_bg, font = ('helvetica', 9, 'bold'), text = str(label)) #labelling the colour codes
            l.grid(row = r, column = c+1, columnspan = colspan)
            if c != 11:
                r += 1
            else:
                c += 3
            if r == 5:
                r = 2
                c += 3
            
        p = periodic_table() #calling the class
        gr = p.groups
        pr = p.periods
        row = 2
        column = 0
        display1 = False
        display2 = False
        lanthanides = []
        actinides = []
        fg = 'white'
        for period in pr.keys(): #creating all the buttons based on the periods
            for element in pr[period]:
                column = p.group(element) #setting each columns to correspond to groups
                t = p.element_type(element) #returning the class of element
                bg = self.colour_code[t][0] #setting button colour according to colour code
                if 57 <= p.atomic_number(element) <= 71: #to separate the lanthanides block
                    lanthanides.append(element)
                    if display1 == False:
                        button = Button(self.main_frame, text = '57-71 ', font = ('arial black', 12),  bg = bg, disabledforeground = 'white', fg = fg, width = 3, height = 1, state = 'disabled')
                        button.grid(row = row, column = column, ipadx = 8.6, ipady = 9)
                        display1 = True
                elif 89 <= p.atomic_number(element) <= 103: #to separate the actinides block
                    actinides.append(element)
                    if display2 == False:
                        button = Button(self.main_frame, text = ' 89-103 ', font = ('arial black', 12), bg = bg, disabledforeground = 'white',  width = 3, fg = fg, height = 1, state = 'disabled')
                        button.grid(row = row, column = column, ipadx = 9.4, ipady = 9)
                        display2 = True
                else:
                    button = Button(self.main_frame, text = element, font = ('arial black', 18), bg = bg, fg = fg, width = 3, command = lambda i=element: self.output(i)) #each button assigned to the same function
                    button.grid(row = row, column = column)
                    button.bind('<Enter>', lambda e,x=element: self.change_colour(x, 'enter')) #for dynamic colour change when the mouse hovers over each button
                    button.bind('<Leave>', lambda e,x=element: self.change_colour(x, 'leave'))
                    self.element_buttons[element] = button #storing button object into a dictionary with the corresponding element
                                        
            row += 1 #to move across the periods

        row += 1   #increase in row for the lanthanide buttons
        column = 1
        for lanthanide in lanthanides:
            bg = self.colour_code['Lanthanide'][0]
            column += 1
            button = Button(self.main_frame, text = lanthanide, font = ('arial black', 18, 'bold'), bg = bg, fg = fg, width = 3, command = lambda i=lanthanide: self.output(i))
            button.grid(row = row, column = column)
            button.bind('<Enter>', lambda e,x=lanthanide: self.change_colour(x, 'enter'))
            button.bind('<Leave>', lambda e,x=lanthanide: self.change_colour(x, 'leave'))
            self.element_buttons[lanthanide] = button

        row += 1 #increase in row for the actinides buttons
        column = 1
        for actinide in actinides:
            bg = self.colour_code['Actinide'][0]
            column += 1
            button = Button(self.main_frame, text = actinide, font = ('arial black', 18, 'bold'), bg = bg, fg = fg, width = 3, command = lambda i=actinide: self.output(i))
            button.grid(row = row, column = column)
            button.bind('<Enter>', lambda e,x=actinide: self.change_colour(x, 'enter'))
            button.bind('<Leave>', lambda e,x=actinide: self.change_colour(x, 'leave'))
            self.element_buttons[actinide] = button

        self.info_box = Text(self.bottom_frame, font = ('courier new', 15), width = 75, height = 10, state = 'disabled') #info box to display the output
        self.info_box.pack() 

        self.root.mainloop() #necessary loop for Tk()

    def change_colour(self, element, e): #makes buttons change colour when mouse hovers over them
        p = periodic_table()
        t = p.element_type(element)
        if e == 'enter':
            col = self.colour_code[t][1]
        else:
            col = self.colour_code[t][0]
        self.element_buttons[element].config(bg = col)

    #def show_info(self): #displays a message when mouse hovers over the 'Visitors' label
        #self.info.bind_widget(self.visitor_count, balloonmsg = 'Click for visitor details')

    def output(self, element): #returns the properties of the element button
        pt = periodic_table()
        properties = pt.properties(element)
        values = properties.values()
        op = ''
        line = 1
        label_length = {}
        for label, item in properties.items():
            if label == 'Electronic Configuration': #to format electronic configuration as a string
                x = item
                item = ''
                for n in x:
                    item += str(n)+','
                item = item[0:len(item)-1]
            op += f'{label}: {item}\n'
            label_length[label] = len(str(item)) #to store the length of the values of properties

        self.info_box.config(state = 'normal')
        self.info_box.tag_config('element', foreground = 'green') #to display values in green
        self.info_box.delete('1.0', END) #to delete previous output
        self.info_box.insert('1.0', op) #to display the output
        for l1, l2 in label_length.items():
            x = f'{line}.{len(l1)+1}'
            gap = len(l1) + l2 + 2
            y = f'{line}.{gap}'
            self.info_box.tag_add('element', x, y) #colour the specified strings in green
            line += 1
            
        self.info_box.config(state = 'disabled') #setting output box to be read-only

    def register(self): #displays the user details when the user label is clicked
        #with open('visitor_details.dat', 'rb') as f:
            #details = pickle.load(f)
        root = Tk() #creates anoter window
        row = 0
        column = 0
        for key in details.keys(): #creates label for each key in user-details dictionary
            Label(root, text = key, font = ('helvetica', 16, 'bold')).grid(row = row, column = column, padx = 50)
            column += 1 #to position each label correctly

        row = 1 #moves to the next row
        column = -1 #sets column to -1 so as to make it 0 when it enters the loop
        for value in details.values():
            row = 1 #sets row back to the beginning
            column += 1 #increases column
            for detail in value: #creates label for each user detail
                Label(root, text = detail, font = ('helvetica', 16)).grid(row = row, column = column)
                row += 1 #increases row

        root.mainloop() #necessary loop for Tk()


x = GUI_table() #calling the table
