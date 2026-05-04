
# Bot Commands
Your Telegram bot should support:

/start
/today
/progress
/checkin
/courses
/switch
/reset
/help

# MVP Run Steps

```bash
mkdir mentor-bot
cd mentor-bot

python -m venv venv
source venv/bin/activate

pip install -r requirements.txt

```
Create .env.

Then run
```bash
python -m app.main
```