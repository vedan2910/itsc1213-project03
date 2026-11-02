import turtle

class BarChart:
    def __init__(self, title, x_label, source):
        """Initializes the window tracking strings and sets up canvas dimensions."""
        self.title = title
        self.x_label = x_label
        self.source = source
        
        # Define fixed canvas pixel dimensions internally
        self.width = 800
        self.height = 600
        
        # Set up the Turtle Screen
        self.screen = turtle.Screen()
        self.screen.setup(width=self.width, height=self.height)
        self.screen.title(self.title)
        self.screen.bgcolor("white")
        
        # Turn off tracer to ensure instantaneous frame updates (no flickering)
        self.screen.tracer(0)
        
        # Pen used to draw bars and text labels
        self.drawer = turtle.Turtle()
        self.drawer.hideturtle()
        self.drawer.speed(0)
        
    def draw_bar(self, x, y, width, height, label, value, color):
        """Draws an individual horizontal bar rectangle with its labels."""
        self.drawer.penup()
        self.drawer.goto(x, y)
        self.drawer.pendown()
        
        # Render the bar color fill
        self.drawer.fillcolor(color)
        self.drawer.begin_fill()
        for _ in range(2):
            self.drawer.forward(width)
            self.drawer.left(90)
            self.drawer.forward(height)
            self.drawer.left(90)
        self.drawer.end_fill()
        
        # Draw the country name label (left of the bar base)
        self.drawer.penup()
        self.drawer.goto(x - 10, y + (height / 4))
        self.drawer.write(label, align="right", font=("Arial", 11, "bold"))
        
        # Draw the dynamic numeric value (right of the bar end)
        self.drawer.goto(x + width + 10, y + (height / 4))
        self.drawer.write(f"{int(value):,}", align="left", font=("Arial", 11, "normal"))

    def draw_frame(self, bars, time_label):
        """Wipes the canvas, sorts the items, and updates the display for a single frame."""
        self.drawer.clear()  # Erase the prior frame's drawings
        
        # Sort bars from highest population to lowest population for the ranking
        sorted_bars = sorted(bars, key=lambda b: b.value, reverse=True)
        
        # Explicitly indexing item [0] to secure max value scaling calculation safely
        max_value = sorted_bars[0].value if sorted_bars else 1
        max_bar_width = self.width * 0.55  # Max width is 55% of canvas size
        
        start_x = -self.width / 5
        start_y = self.height / 4
        bar_height = 30
        gap = 15
        
        # Region color dictionary configuration
        category_colors = {
            "Asia": "#FF5733",
            "Northern America": "#33FF57",
            "Europe": "#3357FF"
        }
        
        # Loop through and draw each bar based on the current month's rankings
        for i, bar in enumerate(sorted_bars):
            scaled_width = (bar.value / max_value) * max_bar_width
            current_y = start_y - (i * (bar_height + gap))
            color = category_colors.get(bar.category, "#CCCCCC")
            
            self.draw_bar(start_x, current_y, scaled_width, bar_height, bar.name, bar.value, color)
            
        # Draw static titles, axes labels, and background source tracking properties
        self.drawer.penup()
        
        # Title text (top center)
        self.drawer.goto(0, self.height / 2 - 40)
        self.drawer.write(self.title, align="center", font=("Arial", 18, "bold"))
        
        # X-Axis metric type label (bottom center alignment)
        self.drawer.goto(0, -self.height / 2 + 50)
        self.drawer.write(self.x_label, align="center", font=("Arial", 12, "italic"))
        
        # Citation source metadata (bottom left alignment layout tracking)
        self.drawer.goto(-self.width / 2 + 30, -self.height / 2 + 20)
        self.drawer.write(self.source, align="left", font=("Arial", 9, "normal"))
        
        # Draw the big background date text tracking the current period
        self.drawer.goto(self.width / 3, -self.height / 3)
        self.drawer.color("gray")
        self.drawer.write(time_label, align="center", font=("Arial", 26, "bold"))
        self.drawer.color("black")  # Reset to primary black color
        
        # Force Turtle canvas to update all visual items at once
        self.screen.update()