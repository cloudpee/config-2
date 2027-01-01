# =============================================================================
#  QTILE CONFIG — cloudpee
#  Order: COLOR → APP → IMPRTS → AUTSTART → BINDS → ... → BOILERPLATE
# =============================================================================
#  HOW TO CHANGE COLORS
#    1. Edit the hex values in SECTION 1.
#    2. Reload Qtile:  MOD + Escape
# =============================================================================


# =============================================================================
#  COLORS
# =============================================================================
#  Pick a preset with THEME, or edit the hex codes directly.

THEME = "route06"

themes = {
    "route06": {
        "base":    "#0d0c0b",   # asphalt at night (bar, gaps)
        "accent":  "#c1440e",   # rust/hazard orange (focused border)
        "accent2": "#3d3a34",   # dark worn metal (unfocused border)
        "wallpaper": "/home/cloudpeea/.config/qtile/wallhaven-4lp37y.png",
    },
}
color_accent    = themes[THEME]["accent"]
color_accent2   = themes[THEME]["accent2"]
wallpaper_image = themes[THEME]["wallpaper"]


# =============================================================================
#  APPS
# =============================================================================
mod      = "mod4"
terminal = "alacritty"
launcher = "rofi -show drun"
browser  = "flatpap run io.gitlab.librewolf-community"
editor   = "vim"


# =============================================================================
#  IMPORTS
# =============================================================================
import os
import subprocess
import time
from collections.abc import Callable

import libqtile.resources
from libqtile import bar, hook, layout, qtile, widget
from libqtile.config import Click, Drag, Group, Key, Match, Output, Screen
from libqtile.lazy import lazy
from libqtile.utils import guess_terminal

# Flatpak apps need this to show up in rofi
os.environ["XDG_DATA_DIRS"] = (
    "/usr/share/qtile:/usr/local/share/:/usr/share/"
    ":/var/lib/flatpak/exports/share"
    ":/home/cloudpeea/.local/share/flatpak/exports/share"
)


# =============================================================================
#  AUTOSTART
# =============================================================================
@hook.subscribe.startup_once
def autostart():
    home = os.path.expanduser("~/.config/qtile/autostart.sh")
    subprocess.call(home)


# =============================================================================
#  KEYBINDS
# =============================================================================
keys = [
    # --- general ---
    Key([mod, "shift"], "Return", lazy.spawn(launcher), desc="Open Rofi"),
    Key([mod], "Return", lazy.spawn(terminal), desc="Open Alacritty"),
    Key([mod], "Tab", lazy.window.kill(), desc="Kill/Close window"),
    Key([mod], "f11", lazy.window.toggle_fullscreen(), desc="Fullscreen Window"),
    Key([mod], "f", lazy.window.toggle_floating(), desc="Float window"),
    Key([mod, "shift"], "Tab", lazy.layout.toggle_split(), desc="Show split windows"),


    # --- config ---

    Key([mod], "Escape", lazy.reload_config(), desc="Reload config"),
    Key([mod], "grave", lazy.spawn("polybar-msg cmd restart"), desc="Restart Polybar"),
    Key([mod, "control"], "Escape",
        lazy.spawn("sudo systemctl poweroff"), desc="Power off the system"),
    # Key([mod], "Escape", lazy.shutdown(), desc="Exit Qtile"),

    # --- focus ---
    Key([mod], "Left",  lazy.layout.left(),  desc="Move focus to left"),
    Key([mod], "Right", lazy.layout.right(), desc="Move focus to right"),
    Key([mod], "Down",  lazy.layout.down(),  desc="Move focus down"),
    Key([mod], "Up",    lazy.layout.up(),    desc="Move focus up"),
    Key([mod], "space", lazy.layout.next(),  desc="Move focus to next window"),

    # --- move windows ---
    Key([mod, "shift"], "Left",  lazy.layout.shuffle_left(),  desc="Move window left"),
    Key([mod, "shift"], "Right", lazy.layout.shuffle_right(), desc="Move window right"),
    Key([mod, "shift"], "Down",  lazy.layout.shuffle_down(),  desc="Move window down"),
    Key([mod, "shift"], "Up",    lazy.layout.shuffle_up(),    desc="Move window up"),

    # --- resize ---
    Key([mod, "mod1"], "Left",  lazy.layout.shrink_main(), desc="Grow window to the left"),
    Key([mod, "mod1"], "Right", lazy.layout.grow_main(),   desc="Grow window to the right"),
    Key([mod, "mod1"], "Down",  lazy.layout.shrink(),      desc="Grow window down"),
    Key([mod, "mod1"], "Up",    lazy.layout.grow(),        desc="Grow window up"),
    Key([mod], "n", lazy.layout.normalize(), desc="Reset all window sizes"),


    # --- app shortcuts (uncomment to enable) ---
    # Key([mod], "j", lazy.spawn(browser), desc="Open Browser"),
    # Key([mod], "k", lazy.spawn(chat), desc="Open Chat Forum"),
    # Key([mod], ";", lazy.spawn(editor), desc="Open Code Editor"),
]

# --- workspaces 1–4 ---
# Auto-placement rules: each Group can have `matches` so windows
# whose wm_class matches are sent there automatically.

from libqtile.config import Key, Group, Match

groups = [
    Group("1", matches=[
        Match(wm_class=["librewolf", "LibreWolf", "org.gitlab.librewolf-community"]),
        Match(wm_class=["helium", "Helium"]),
    ]),
    Group("2"),
    Group("3", matches=[Match(wm_class=["Dolphin", "dolphin", "org.kde.dolphin"])]),
    Group("4", matches=[Match(wm_class="io.github.CoderDayton.nightcap")]),
]

@hook.subscribe.client_managed
#def alacritty_behavior(client):
   # wm_class = client.window.get_wm_class()
    #if not wm_class:
     #   return
    #classes = [c.lower() for c in wm_class if c]
    #if "alacritty" not in classes:
    #    return

    #if client.group.name == "2":
     #   client.maximized = True
    #else:
        #client.enable_floating()
        #client.width = 600
        #client.height = 400
        #client.center()


for i in groups:
    keys.extend([
        Key([mod], i.name, lazy.group[i.name].toscreen(),
            desc=f"Switch to group {i.name}"),
        Key([mod, "shift"], i.name,
            lazy.window.togroup(i.name, switch_group=True),
            desc=f"Switch to & move focused window to group {i.name}"),
    ])

# =============================================================================
#  MOUSE
# =============================================================================
mouse = [
    Drag([mod], "Button1", lazy.window.set_position_floating(),
         start=lazy.window.get_position()),
    Drag([mod], "Button3", lazy.window.set_size_floating(),
         start=lazy.window.get_size()),
    Click([mod], "Button2", lazy.window.bring_to_front()),
]


# =============================================================================
#  LAYOUTS
# =============================================================================
layouts = [
    layout.MonadTall(
        margin=10, border_width=3,
        border_normal=color_accent2, border_focus=color_accent,
    ),
    layout.Bsp(
        margin=10, border_width=3,
        border_normal=color_accent2, border_focus=color_accent,
    ),
    layout.Spiral(
        margin=10, border_width=3,
        border_normal=color_accent2, border_focus=color_accent,
    ),
    layout.Max(
        margin=10, border_width=3,
        border_normal=color_accent2, border_focus=color_accent,
    ),
]


# =============================================================================
#  FLOATING WINDOWS
# =============================================================================
floating_layout = layout.Floating(
    float_rules=[
        *layout.Floating.default_float_rules,
        Match(wm_class="confirmreset"),
        Match(wm_class="makebranch"),
        Match(wm_class="maketag"),
        Match(wm_class="ssh-askpass"),
        Match(title="branchdialog"),
        Match(title="pinentry"),
    ],
    border_normal=color_accent2, border_focus=color_accent, border_width=3,
)


# =============================================================================
#  SCREENS / WALLPAPER / BAR
# =============================================================================
screens = [
    Screen(
        # --- built-in bar (commented out; uncomment to enable) ---
        # bottom=bar.Bar(
        #     [
        #         widget.CurrentLayout(),
        #         widget.GroupBox(),
        #         widget.Prompt(),
        #         widget.WindowName(),
        #         widget.Chord(
        #             chords_colors={"launch": ("#ff0000", "#ffffff")},
        #             name_transform=lambda name: name.upper(),
        #         ),
        #         widget.Systray(),
        #         widget.Clock(format="%d/%m/%Y | %a %I:%M %p"),
        #         widget.Sep(),
        #         widget.Wlan(),
        #         widget.Sep(),
        #         widget.PulseVolume(),
        #         widget.QuickExit(),
        #     ],
        #     24,
        #     background=color_base,
        #     border_width=[2, 0, 2, 0],
        #     border_color=["ff00ff", "000000", "ff00ff", "000000"],
        # ),
        wallpaper=wallpaper_image,
        wallpaper_mode="fill",
    ),
]


# =============================================================================
#  UI / BEHAVIOUR DEFAULTS  (leave alone)
# =============================================================================
widget_defaults = dict(font="sans", fontsize=12, padding=3)
extension_defaults = widget_defaults.copy()

fake_screens: list[Screen] | None = None
generate_screens: Callable[[list[Output]], list[Screen]] | None = None

dgroups_key_binder = None
dgroups_app_rules = []
follow_mouse_focus = True
bring_front_click = False
floats_kept_above = True
cursor_warp = False
auto_fullscreen = True
focus_on_window_activation = "smart"
focus_previous_on_window_remove = False
reconfigure_screens = True
auto_minimize = True

wl_input_rules = None
wl_xcursor_theme = None
wl_xcursor_size = 24
idle_timers = []
idle_inhibitors = []

wmname = "LG3D"


# =============================================================================
#  EXTRA HOOKS  
# =============================================================================
@hook.subscribe.startup_complete
def start_color_tools():
    time.sleep(2)  # give X11 / Flatpak time to start
    subprocess.Popen(
        [
            "flatpak", "run", "--command=vibrant-cli",
            "io.github.libvibrant.vibrantLinux", "eDP", "2.90",
        ],
        stderr=open("/tmp/vibrant.log", "w"),
    )
    subprocess.Popen(["xsct", "3000"])

x11_sync_selections = True

