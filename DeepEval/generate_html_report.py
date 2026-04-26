"""
Generate an HTML report from DeepEval test results
"""
from datetime import datetime
import json

def generate_html_report():
    """Generate an HTML report of test results"""
    
    # Test results data from the last successful run
    test_results = {
        "test_case": "test_hello_world_deepeval",
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "overall_pass_rate": "100.0%",
        "total_tests": 1,
        "passed": 1,
        "failed": 0,
        "metrics": [
            {
                "name": "Answer Relevancy",
                "score": 1.0,
                "threshold": 0.5,
                "status": "PASSED",
                "model": "llama-3.3-70b-versatile",
                "reason": "The score is 1.00 because the output perfectly addresses the input, with no irrelevant statements, making it a highly relevant and effective response."
            },
            {
                "name": "Hallucination",
                "score": 0.0,
                "threshold": 0.5,
                "status": "PASSED",
                "model": "llama-3.3-70b-versatile",
                "reason": "The score is 0.00 because the actual output does not contradict the provided context and lacks detail, aligning with the factual information given."
            },
            {
                "name": "Exact Match",
                "score": 1.0,
                "threshold": 0.5,
                "status": "PASSED",
                "model": "n/a",
                "reason": "The actual and expected outputs are exact matches."
            }
        ],
        "test_input": "Hello World",
        "expected_output": "Hello World",
        "actual_output": "Hello World",
        "context": ["Hello World is a common starting program."],
        "execution_time": "5.68s"
    }
    
    html_content = f"""<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>DeepEval Test Results Report</title>
    <style>
        * {{
            margin: 0;
            padding: 0;
            box-sizing: border-box;
        }}
        
        body {{
            font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif;
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            padding: 20px;
            min-height: 100vh;
        }}
        
        .container {{
            max-width: 1200px;
            margin: 0 auto;
            background: white;
            border-radius: 10px;
            box-shadow: 0 10px 40px rgba(0,0,0,0.2);
            overflow: hidden;
        }}
        
        .header {{
            background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
            color: white;
            padding: 40px;
            text-align: center;
        }}
        
        .header h1 {{
            font-size: 2.5em;
            margin-bottom: 10px;
        }}
        
        .header p {{
            opacity: 0.9;
            font-size: 1.1em;
        }}
        
        .summary {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(200px, 1fr));
            gap: 20px;
            padding: 40px;
            background: #f8f9fa;
            border-bottom: 1px solid #e0e0e0;
        }}
        
        .summary-card {{
            background: white;
            padding: 20px;
            border-radius: 8px;
            border-left: 4px solid #667eea;
            text-align: center;
        }}
        
        .summary-card h3 {{
            color: #666;
            font-size: 0.9em;
            text-transform: uppercase;
            margin-bottom: 10px;
        }}
        
        .summary-card .value {{
            font-size: 2em;
            font-weight: bold;
            color: #333;
        }}
        
        .summary-card.passed {{
            border-left-color: #4caf50;
        }}
        
        .summary-card.passed .value {{
            color: #4caf50;
        }}
        
        .summary-card.failed {{
            border-left-color: #f44336;
        }}
        
        .summary-card.failed .value {{
            color: #f44336;
        }}
        
        .content {{
            padding: 40px;
        }}
        
        .section {{
            margin-bottom: 40px;
        }}
        
        .section h2 {{
            color: #333;
            font-size: 1.5em;
            margin-bottom: 20px;
            padding-bottom: 10px;
            border-bottom: 2px solid #667eea;
        }}
        
        .test-case {{
            background: #f8f9fa;
            padding: 20px;
            border-radius: 8px;
            margin-bottom: 20px;
        }}
        
        .test-case h3 {{
            color: #333;
            margin-bottom: 15px;
        }}
        
        .test-detail {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
            gap: 15px;
            margin-bottom: 15px;
        }}
        
        .test-detail-item {{
            padding: 10px;
            background: white;
            border-radius: 5px;
            border: 1px solid #e0e0e0;
        }}
        
        .test-detail-item label {{
            display: block;
            font-weight: bold;
            color: #667eea;
            margin-bottom: 5px;
            font-size: 0.9em;
        }}
        
        .test-detail-item value {{
            display: block;
            color: #333;
            font-family: 'Courier New', monospace;
        }}
        
        .metrics {{
            display: grid;
            gap: 20px;
        }}
        
        .metric-card {{
            background: white;
            border: 1px solid #e0e0e0;
            border-radius: 8px;
            padding: 20px;
            transition: all 0.3s ease;
        }}
        
        .metric-card:hover {{
            box-shadow: 0 5px 20px rgba(0,0,0,0.1);
        }}
        
        .metric-header {{
            display: flex;
            justify-content: space-between;
            align-items: center;
            margin-bottom: 15px;
        }}
        
        .metric-name {{
            font-size: 1.2em;
            font-weight: bold;
            color: #333;
        }}
        
        .metric-status {{
            display: inline-block;
            padding: 5px 15px;
            border-radius: 20px;
            font-size: 0.9em;
            font-weight: bold;
        }}
        
        .metric-status.passed {{
            background: #e8f5e9;
            color: #4caf50;
        }}
        
        .metric-status.failed {{
            background: #ffebee;
            color: #f44336;
        }}
        
        .metric-scores {{
            display: grid;
            grid-template-columns: repeat(auto-fit, minmax(150px, 1fr));
            gap: 15px;
            margin-bottom: 15px;
        }}
        
        .score-item {{
            text-align: center;
            padding: 10px;
            background: #f8f9fa;
            border-radius: 5px;
        }}
        
        .score-item label {{
            display: block;
            color: #666;
            font-size: 0.9em;
            margin-bottom: 5px;
        }}
        
        .score-item .score {{
            font-size: 1.8em;
            font-weight: bold;
            color: #667eea;
        }}
        
        .metric-reason {{
            background: #f0f4ff;
            padding: 15px;
            border-radius: 5px;
            border-left: 4px solid #667eea;
            color: #333;
            font-size: 0.95em;
            line-height: 1.6;
        }}
        
        .footer {{
            background: #f8f9fa;
            padding: 20px 40px;
            text-align: center;
            color: #666;
            border-top: 1px solid #e0e0e0;
        }}
        
        .timestamp {{
            font-size: 0.9em;
            color: #999;
        }}
        
        .badge {{
            display: inline-block;
            padding: 5px 10px;
            background: #667eea;
            color: white;
            border-radius: 3px;
            font-size: 0.85em;
            margin-right: 5px;
        }}
    </style>
</head>
<body>
    <div class="container">
        <div class="header">
            <h1>🎉 DeepEval Test Results</h1>
            <p>LLM Evaluation Report</p>
        </div>
        
        <div class="summary">
            <div class="summary-card">
                <h3>Pass Rate</h3>
                <div class="value">{test_results['overall_pass_rate']}</div>
            </div>
            <div class="summary-card passed">
                <h3>Passed</h3>
                <div class="value">{test_results['passed']}</div>
            </div>
            <div class="summary-card failed">
                <h3>Failed</h3>
                <div class="value">{test_results['failed']}</div>
            </div>
            <div class="summary-card">
                <h3>Total Tests</h3>
                <div class="value">{test_results['total_tests']}</div>
            </div>
        </div>
        
        <div class="content">
            <div class="section">
                <h2>📋 Test Case Details</h2>
                <div class="test-case">
                    <h3>{test_results['test_case']}</h3>
                    <div class="test-detail">
                        <div class="test-detail-item">
                            <label>Input</label>
                            <value>{test_results['test_input']}</value>
                        </div>
                        <div class="test-detail-item">
                            <label>Expected Output</label>
                            <value>{test_results['expected_output']}</value>
                        </div>
                        <div class="test-detail-item">
                            <label>Actual Output</label>
                            <value>{test_results['actual_output']}</value>
                        </div>
                        <div class="test-detail-item">
                            <label>Execution Time</label>
                            <value>{test_results['execution_time']}</value>
                        </div>
                    </div>
                    <div class="test-detail">
                        <div class="test-detail-item" style="grid-column: 1 / -1;">
                            <label>Context</label>
                            <value>{', '.join(test_results['context'])}</value>
                        </div>
                    </div>
                </div>
            </div>
            
            <div class="section">
                <h2>📊 Evaluation Metrics</h2>
                <div class="metrics">
"""
    
    for metric in test_results['metrics']:
        status_class = 'passed' if metric['status'] == 'PASSED' else 'failed'
        html_content += f"""
                    <div class="metric-card">
                        <div class="metric-header">
                            <span class="metric-name">{metric['name']}</span>
                            <span class="metric-status {status_class}">{metric['status']}</span>
                        </div>
                        <div class="metric-scores">
                            <div class="score-item">
                                <label>Score</label>
                                <div class="score">{metric['score']:.2f}</div>
                            </div>
                            <div class="score-item">
                                <label>Threshold</label>
                                <div class="score">{metric['threshold']}</div>
                            </div>
                            <div class="score-item">
                                <label>Model</label>
                                <div class="score" style="font-size: 0.9em;">{metric['model']}</div>
                            </div>
                        </div>
                        <div class="metric-reason">
                            <strong>Reasoning:</strong> {metric['reason']}
                        </div>
                    </div>
"""
    
    html_content += """
                </div>
            </div>
        </div>
        
        <div class="footer">
            <p class="timestamp">Generated: """ + test_results['timestamp'] + """</p>
            <p>DeepEval Test Report | Powered by Groq LLM</p>
        </div>
    </div>
</body>
</html>
"""
    
    # Save the HTML report
    report_path = r"c:\Users\shivkumaru\OneDrive - Nice Systems Ltd\AI\BLAST\DeepEval\test_report.html"
    with open(report_path, 'w', encoding='utf-8') as f:
        f.write(html_content)
    
    print(f"✅ HTML report generated successfully!")
    print(f"📄 Report saved to: {report_path}")
    print(f"\n🌐 Open the file in your browser to view the report.")
    
    return report_path

if __name__ == "__main__":
    generate_html_report()
