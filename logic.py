from PyQt6.QtWidgets import *
from gui import *
from cand_widget import *
from result_widget import *
import csv
import re

class Logic(QMainWindow, Ui_MainWindow):
    """
    Class that contains vote menu gui logic.
    """
    count_john = 0      # default value
    count_jane = 0      # default value

    with open('Vote Results.csv', 'w', newline='') as output_csv_file:      # set up file for new votes
        content = csv.writer(output_csv_file)
        content.writerow(['Voter ID', 'Candidate'])

    def __init__(self) -> None:
        """
        Method to initialize logic and set button functions.
        """
        super().__init__()
        self.setupUi(self)
        self.button_votemenu.clicked.connect(lambda : self.open_candidate_window())
        self.button_results.clicked.connect(lambda : self.open_results_window())

    def open_candidate_window(self) -> None:
        """
        Method to open the candidate window.
        """
        self.candidate_window = CandidateWindow()
        self.candidate_window.show()

    def open_results_window(self) -> None:
        """
        Method to open the results window.
        """
        self.results_window = ResultWindow()
        self.results_window.show()
        self.close()

class CandidateWindow(QWidget, Ui_CandidateWindow):
    """
    Class that contains candidate menu gui logic.
    """
    def __init__(self) -> None:
        """
        Method to initialize logic and set button functions.
        """
        super().__init__()
        self.setupUi(self)
        self.button_vote.clicked.connect(lambda: self.vote())

    def vote(self) -> None:
        """
        Method to submit candidate vote.
        """
        voter_id = str(self.input_id.text()).strip()
        try:
            if not id or len(voter_id) != 6 or voter_id.isdigit() == False:         # ID error handling
                self.label_message.setStyleSheet('color: yellow')
                raise ValueError('Enter Valid ID')

            with open('Vote Results.csv', 'r+', newline='') as csv_file:            # ID search/duplicate error handling
                for line in csv_file:
                    line = line.rstrip()
                    if re.search(voter_id, line):
                        self.label_message.setStyleSheet('color: red')
                        raise ValueError('Already Voted')

                if self.radio_john.isChecked():
                    Logic.count_john += 1
                    candidate = str(self.radio_john.text())
                    self.radio_john.setText(candidate)

                elif self.radio_jane.isChecked():
                    Logic.count_jane += 1
                    candidate = str(self.radio_jane.text())
                    self.radio_jane.setText(candidate)

                else:                                                               # Vote selection error handling
                    self.label_message.setStyleSheet('color: yellow')
                    raise ValueError('Please Select Candidate')

                vote = [voter_id, candidate]                                        # Input to CSV file
                content = csv.writer(csv_file)
                content.writerow([vote[0], vote[1]])
            self.close()

        except ValueError as e:
            self.label_message.setText(f'{e}')

class ResultWindow(QWidget, Ui_ResultWindow):
    """
    Class that contains results menu gui logic.
    """
    def __init__(self) -> None:
        """
        Method to initialize results window and display results.
        """
        super().__init__()
        self.setupUi(self)
        john_votes = str(Logic.count_john).strip()
        jane_votes = str(Logic.count_jane).strip()
        total_votes = str(Logic.count_john + Logic.count_jane).strip()
        self.label_johnresult.setText(john_votes)
        self.label_janeresult.setText(jane_votes)
        self.label_voternum.setText(total_votes)