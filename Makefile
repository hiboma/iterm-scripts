AUTOLAUNCH_DIR := $(HOME)/Library/Application Support/iTerm2/Scripts/AutoLaunch
SCRIPTS := mru_tabs.py

.PHONY: install uninstall

install:
	@mkdir -p "$(AUTOLAUNCH_DIR)"
	@for script in $(SCRIPTS); do \
		ln -sf "$(CURDIR)/$$script" "$(AUTOLAUNCH_DIR)/$$script"; \
		echo "Linked $$script -> $(AUTOLAUNCH_DIR)/$$script"; \
	done

uninstall:
	@for script in $(SCRIPTS); do \
		rm -f "$(AUTOLAUNCH_DIR)/$$script"; \
		echo "Removed $(AUTOLAUNCH_DIR)/$$script"; \
	done
