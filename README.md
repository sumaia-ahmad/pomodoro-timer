# 🍅 Professional Pomodoro Timer

A feature-rich Pomodoro timer application built with Python and Tkinter, designed to boost your productivity with advanced task management, goal tracking, and detailed analytics.

![Python](https://img.shields.io/badge/python-3.7+-blue.svg)
![License](https://img.shields.io/badge/license-MIT-green.svg)
![Platform](https://img.shields.io/badge/platform-macOS%20%7C%20Windows%20%7C%20Linux-lightgrey.svg)

## ✨ Features

### Core Functionality
- ⏱️ **Pomodoro Timer** - Classic 25/5/20 intervals with visual countdown
- ⏸️ **Pause/Resume** - Full control over your sessions
- 🔄 **Auto-cycling** - Automatic transition between work and break sessions
- ✅ **Session Tracking** - Visual checkmarks for completed sessions

### Task Management
- 📋 **Task Queue** - Organize multiple tasks with priorities (High/Medium/Low)
- 📝 **Current Task** - Set and track what you're working on
- ✅ **Task Completion** - Mark tasks as complete
- 🎯 **Task Selection** - Pick from queue to start working

### Goals & Achievements
- 🎯 **Daily Goals** - Set target sessions per day (default: 8)
- 📆 **Weekly Goals** - Track weekly productivity (default: 40 sessions)
- 🏆 **Achievement System** - Unlock 5 achievements as you progress:
  - 🎯 First Step (1 session)
  - 🔥 On Fire (10 sessions)
  - 💪 Strong (25 sessions)
  - 🏆 Champion (50 sessions)
  - 👑 Master (100 sessions)

### Analytics & Insights
- 📊 **Statistics Dashboard** - Total sessions, minutes, hours, and achievements
- 📅 **Calendar View** - Monthly view with daily session counts
- 📈 **Productivity Charts**:
  - Last 7 days activity bar chart
  - Most productive hours analysis
  - Weekly comparison trends
- 📝 **Session History** - Complete log of all completed sessions

### Customization
- ⚙️ **Customizable Timers** - Adjust work/break durations to your preference
- 🎨 **Clean UI** - Beautiful yellow-themed interface
- 🔔 **Smart Notifications**:
  - macOS native notifications
  - System sounds (Glass.aiff on macOS)
  - Custom popup dialogs
- 🪟 **Always-on-top** - Notifications appear above all apps

### Data Management
- 💾 **Auto-save** - All data automatically saved to JSON
- 🔄 **Persistent Storage** - Settings and history preserved between sessions
- 🗑️ **Reset Option** - Clear all data and start fresh

## 🚀 Quick Start

### Prerequisites
- Python 3.7 or higher
- tkinter (usually included with Python)

### Installation

1. **Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/pomodoro-timer.git
cd pomodoro-timer
```

2. **Run the application**

**macOS/Linux:**
```bash
# Option 1: Double-click
Double-click on Pomodoro.command

# Option 2: Terminal
chmod +x Pomodoro.command
./Pomodoro.command

# Option 3: Direct Python
python3 main.py
```

**Windows:**
```bash
python main.py
```

### 📌 Pro Tip: Add to Dock/Taskbar
- **macOS:** Drag `Pomodoro.command` to your Dock
- **Windows:** Create a shortcut to `main.py`
- **Linux:** Create a desktop entry

## 📖 How to Use

### Basic Workflow
1. **Set Your Task** - Click "📝 Task" or "📋 Queue" to add tasks
2. **Start Timer** - Click "Start" to begin a 25-minute work session
3. **Work** - Focus on your task until the timer ends
4. **Take a Break** - Automatic 5-minute break (20 minutes after 4 sessions)
5. **Repeat** - Continue the cycle

### Advanced Features

#### Task Queue Management
1. Click **📋 Queue**
2. Add tasks with **➕ Add Task**
3. Set priorities: High 🔴, Medium 🟡, Low 🟢
4. **🎯 Select** to work on a task
5. **✅ Complete** when done

#### Goal Tracking
1. Click **🎯 Goals**
2. View your daily/weekly progress
3. Edit goals to match your targets
4. Stay motivated with visual progress bars!

#### Analytics
- **📊 Stats** - Overview + achievements + recent sessions
- **📅 Calendar** - Monthly view of all sessions
- **📈 Charts** - Visual trends and patterns

#### Settings
- **⚙️ Settings** - Customize timer durations
- **🗑️ Reset All Data** - Start fresh (use with caution!)

## 🎨 Screenshots

```
┌─────────────────────────────┐
│       🍅 Pomodoro Timer     │
│          Timer              │
│     ┌───────────────┐       │
│     │   🍅          │       │
│     │    25:00      │       │
│     └───────────────┘       │
│  [Start] [Pause] [Reset]    │
│         ✔✔✔✔                │
│   Task: Learning Python     │
│ [📝Task] [📋Queue] [⚙️Set]  │
│ [🎯Goals] [📊Stats] [📅Cal] │
│         [📈Charts]          │
└─────────────────────────────┘
```

## 🗂️ Project Structure

```
pomodoro-start/
├── main.py              # Main application code (750+ lines)
├── tomato.png           # Timer icon
├── Pomodoro.command     # macOS launcher script
├── run_pomodoro.sh      # Alternative launcher
├── pomodoro_data.json   # Auto-generated data file
└── README.md            # This file
```

## ⚙️ Default Settings

| Setting | Default | Customizable |
|---------|---------|--------------|
| Work Session | 25 minutes | ✅ |
| Short Break | 5 minutes | ✅ |
| Long Break | 20 minutes | ✅ |
| Daily Goal | 8 sessions | ✅ |
| Weekly Goal | 40 sessions | ✅ |

## 🛠️ Technical Details

- **Language:** Python 3.7+
- **GUI Framework:** Tkinter
- **Data Storage:** JSON
- **Platform:** Cross-platform (macOS, Windows, Linux)
- **Dependencies:** Standard library only (no external packages needed!)
- **Lines of Code:** 750+
- **Code Level:** Intermediate

### Key Concepts Used
- Object-oriented design with functions
- Event-driven programming
- File I/O and JSON serialization
- Date/time operations
- GUI programming with Tkinter
- System integration (macOS notifications)
- State management
- Data visualization (text-based charts)

## 📚 Learning Resources

This project is great for learning:
- Python fundamentals
- Tkinter GUI development
- File operations and data persistence
- Time-based applications
- State management
- User experience design

## 🤝 Contributing

Contributions are welcome! Feel free to:
- 🐛 Report bugs
- 💡 Suggest new features
- 🔧 Submit pull requests
- ⭐ Star the repository

## 📝 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- Pomodoro Technique® by Francesco Cirillo
- Inspired by productivity and focus methodologies
- Built as a learning project with Claude Code

## 📧 Contact

Created with ❤️ for productivity enthusiasts

---

**Happy Productivity! 🍅✨**

*Remember: The Pomodoro Technique is about working smarter, not harder!*
