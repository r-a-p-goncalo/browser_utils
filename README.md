# BrowserUtils

A command-line tool that opens a browser and allows executing utility commands
for interacting with web services such as YouTube.

The project is currently a prototype.

## Features

- Interactive command loop
- Browser automation using Playwright
- Modular command system
- Easily extendable command registration

## Installation

Clone the repository:

git clone https://github.com/username/browserutils
cd browserutils

Install dependencies:

pip install -e .

Install Playwright browser:

playwright install

## Usage

Run:

browserutils

Example session:

> help
> youtube-download video_id=...
> exit

## Architecture

The project is structured around **Interactors**, which define commands that
operate on a specific context.

- `Interactor`
- `BrowserInteractor`
- Command modules

Commands are registered via a decorator system.

## Project Structure

src/browserutils/
    app.py
    cli.py
    command_flow.py
    commands/