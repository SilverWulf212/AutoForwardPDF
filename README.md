# AutoForwardPDF

## Description
AutoForwardPDF is a Python-based application designed to automate the process of forwarding PDF files. It aims to leverage Google services like Gmail and Google Drive for seamless integration and automation. The project is currently under development, with a user-friendly GUI planned for easy interaction.

## Features (Planned)
*   **Automated PDF Forwarding:** Automatically forward PDF files based on user-defined criteria.
*   **Google Services Integration:** Seamlessly integrate with Gmail for sending emails and Google Drive for storing PDF files.
*   **User-Friendly GUI:** A Tkinter-based graphical user interface for easy configuration and operation.
*   **Logging:** Keep track of application activity, including successful forwarding and any errors encountered.

## Dependencies
The project relies on the following Python libraries:

*   `google-auth`: Handles authentication with Google services.
*   `google-auth-oauthlib`: Provides OAuth 2.0 support for Google authentication.
*   `google-api-python-client`: Allows interaction with Google APIs, such as Gmail and Google Drive.
*   `requests`: A simple HTTP library for making requests (potentially used for API interactions or other web-related tasks).
*   `tk`: The Tkinter library for creating the graphical user interface.
*   `pyinstaller`: Used to package the Python application into a standalone executable.

## Setup and Installation
1.  **Clone the repository:**
    ```bash
    git clone <repository-url>
    cd AutoForwardPDF
    ```
2.  **Install dependencies:**
    Make sure you have Python and pip installed. Then, install the required libraries using the `requirements.txt` file:
    ```bash
    pip install -r requirements.txt
    ```

## Usage (Planned)
Once the GUI is implemented, users will be able to:
1.  Configure their Google account credentials securely.
2.  Specify the source of PDF files (e.g., a local folder, an email account).
3.  Define rules for forwarding PDFs (e.g., recipient email addresses, Drive folder).
4.  Start/stop the automated forwarding process.
5.  View logs of the application's activity.

## Contributing
Contributions are welcome! If you'd like to contribute to this project, please follow these steps:
1.  Fork the repository.
2.  Create a new branch for your feature or bug fix (`git checkout -b feature/your-feature-name` or `bugfix/your-bug-fix`).
3.  Make your changes and commit them with clear and descriptive messages.
4.  Push your changes to your forked repository.
5.  Create a Pull Request (PR) to the main repository, detailing the changes you've made.

## License
This project is currently unlicensed. It is recommended to add an open-source license such as the MIT License.

**[Placeholder for License Text]**

If a `LICENSE` file does not exist, please create one (e.g., `LICENSE.md` or `LICENSE`) and add the chosen license text to it.
