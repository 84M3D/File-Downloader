# Telegram File Downloader Bot

This is a simple Telegram bot that downloads files from provided URLs and sends them back to the user via Telegram. The bot is built using Python and the "pyTelegramBotAPI" library.

## Features
- Responds to "/start" and "/help" commands with a welcome message in Persian.
- Downloads files from any valid URL provided by the user.
- Sends the downloaded file back to the user as a Telegram document.
- Automatically removes the downloaded file from the server after sending it.
- Handles errors gracefully and informs the user if a download fails.

## Requirements
The bot requires the following Python libraries, as specified in "requirements.txt":

- "certifi==2025.10.5"
- "charset-normalizer==3.4.4"
- "idna==3.11"
- "pyTelegramBotAPI==4.29.1"
- "python-dotenv==1.1.1"
- "requests==2.32.5"
- "urllib3==2.5.0"

## Installation
1. **Clone the repository** or download the source code.
2. **Install dependencies**:

   pip install -r requirements.txt

3. **Set up environment variables**:
   - Create a ".env" file in the project root.
   - Add your Telegram Bot API token:

     API_TOKEN=your_bot_token_here
     
   - You can obtain a bot token from [BotFather](https://t.me/BotFather) on Telegram.
4. **Run the bot**:
   python main.py

## Usage
1. Start the bot by sending "/start" or "/help" in Telegram.
2. Send a valid URL to a file (e.g., a direct link to an image, PDF, or other downloadable file).
3. The bot will download the file and send it back as a document with the original filename as the caption.
4. If the download or sending process fails, the bot will reply with an error message: "problem downloading the requested file".

## File Structure
- "main.py": The main bot script containing the logic for handling messages and downloading files.
- "requirements.txt": Lists the required Python libraries.
- ".env": Environment file for storing the Telegram Bot API token (not included in version control).
- "downloads/": A directory created automatically to temporarily store downloaded files.

## Notes
- The bot creates a "downloads/" directory to store files temporarily. Files are deleted after being sent to the user.
- Ensure the bot has write permissions in the directory where it runs to create and delete files.
- Telegram has file size limits (50 MB for regular bots, up to 2 GB for premium bots). Ensure the files you send are within these limits.
- The bot currently handles all messages as URLs. Future improvements could include URL validation or support for specific file types.

## License
This project is licensed under the MIT License.