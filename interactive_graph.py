import math

n_values = list(range(1, 51))

y_log    = [math.log2(x) for x in n_values]
y_n      = n_values 
y_nlogn  = [x * math.log2(x) for x in n_values]
y_n2     = [x**2 for x in n_values]

html_content = f"""
<!DOCTYPE html>
<html>
<head>
    <title>Running Times - Interactive Graph</title>
    <script src="https://cdn.plot.ly/plotly-2.27.0.min.js"></script>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 20px; }}
        h1 {{ text-align: center; }}
        #graph {{ width: 100%; height: 600px; }}
    </style>
</head>
<body>
    <h1>Comparison of Running Times (Hover for values)</h1>
    <div id="graph"></div>

    <script>
        var n = {n_values};

        var trace1 = {{
            x: n,
            y: {y_log},
            name: 'log n',
            type: 'scatter',
            mode: 'lines',
            line: {{ color: 'blue', width: 3 }}
        }};

        var trace2 = {{
            x: n,
            y: {y_n},
            name: 'n',
            type: 'scatter',
            mode: 'lines',
            line: {{ color: 'green', width: 3 }}
        }};

        var trace3 = {{
            x: n,
            y: {y_nlogn},
            name: 'n log n',
            type: 'scatter',
            mode: 'lines',
            line: {{ color: 'orange', width: 3 }}
        }};

        var trace4 = {{
            x: n,
            y: {y_n2},
            name: 'n²',
            type: 'scatter',
            mode: 'lines',
            line: {{ color: 'red', width: 3 }}
        }};

        var data = [trace1, trace2, trace3, trace4];

        var layout = {{
            title: 'Time vs Number of Elements',
            xaxis: {{ title: 'Number of elements (n)' }},
            yaxis: {{ title: 'Time (operations)' }},
            hovermode: 'x unified',  // Shows all values at the same x when hovering
            legend: {{ x: 0.02, y: 0.98 }},
            dragmode: 'zoom'
        }};

        Plotly.newPlot('graph', data, layout);
    </script>

    <p style="text-align:center; color:gray; margin-top:20px;">
        💡 Hover over the lines to see exact values. Scroll to zoom. Click legend items to toggle lines.
    </p>
</body>
</html>
"""

with open('graph.html', 'w') as f:
    f.write(html_content)

print("✅ Success! Interactive graph created: 'interactive_graph.html'")
print("📂 Open this file in your web browser (Chrome/Firefox).")