import json
import csv
import os
from datetime import datetime

class ReportGenerator:
    """
    Generates structured JSON and CSV reports from the analysis results.
    """
    def __init__(self, analysis_result, video_path, output_dir="reports"):
        self.result = analysis_result
        self.output_dir = output_dir
        
        # Create a unique filename base
        base_video_name = os.path.splitext(os.path.basename(video_path))[0]
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        self.filename_base = f"{base_video_name}_report_{timestamp}"

    def generate_json_report(self):
        """Saves the analysis result as a JSON file."""
        output_path = os.path.join(self.output_dir, f"{self.filename_base}.json")
        
        # Add metadata to the report
        report_to_save = {
            "metadata": {
                "report_generated_at": datetime.now().isoformat(),
                "video_source": os.path.basename(self.result.get("video_source", "unknown")),
            },
            "analysis_summary": self.result
        }

        with open(output_path, 'w') as f:
            json.dump(report_to_save, f, indent=4)
            
        return output_path

    def generate_csv_report(self):
        """Saves the analysis result as a CSV file."""
        output_path = os.path.join(self.output_dir, f"{self.filename_base}.csv")
        
        with open(output_path, 'w', newline='') as f:
            writer = csv.writer(f)
            
            # Write header
            writer.writerow(["Environment", self.result.get("environment_type", "Unknown")])
            writer.writerow([]) # Spacer
            writer.writerow(["Category", "Item", "Count", "Average Confidence"])

            # Write data rows
            analysis_data = self.result.get("analysis", {})
            for category, items in analysis_data.items():
                if not items:
                    continue
                for item, data in items.items():
                    writer.writerow([
                        category,
                        item,
                        data.get("count", "N/A"),
                        data.get("avg_confidence", "N/A")
                    ])
        
        return output_path
