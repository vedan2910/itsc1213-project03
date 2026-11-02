import turtle
from bar import Bar
from bar_chart import BarChart

def test_single_frame():
    print("Initializing test chart layout sequence...")
    
    # Matching your exact constructor instantiation strings safely
    chart = BarChart("Populated country", "Population", "Source: United Nations")
    
    # Mock data set array tracking
    mock_bars = [
        Bar("India", 1451829, "Asia"),
        Bar("United States", 343256, "Northern America"),
        Bar("United Kingdom", 69074, "Europe")
    ]
    
    # Draw out a test single timestamp frame
    chart.draw_frame(mock_bars, time_label="2025-01-01")
    print("Rendering sequence completed successfully.")
    
    # Stop screen interface until manual pointer click escape action completes
    turtle.exitonclick()

if __name__ == "__main__":
    test_single_frame()