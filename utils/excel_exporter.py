import pandas as pd


class ExcelExporter:

    def export(self, action_logs, output_path):

        df = pd.DataFrame(action_logs)

        df.to_excel(output_path, index=False)

        print(f'Excel report saved to: {output_path}')