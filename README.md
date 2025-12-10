Write a cli time tracker application.
Program should have following features:
1. Start tracking time for some activity. Activity is a string that is passed as an argument.
2. Prepare journal log of tracked items. Output can be in different formats and user chooses which one he wants:
    a. table format
    b. json format
    c. csv format
! Important
> 1. I am not telling you which fields must be in journal log and how to organize your program. You must figure it out by yourself.
> 2. All output regardless of format (table/json/csv) must be written to stdout
> 3. Don't overcomplicate things. It is a simple tracker. When program runs it tracks time, when it shuts down, it must save ending time for tracked activity.
> 4. You must handle Keyboard interrupts scenario.
> 5. Most likely as a user I want to see not only start time and end time, but also a duration. If start time is 10am and end time is 11 30 am, then duration is 1h30m.
> 6. You can just use text files of any format you want to store data.

Don't forget to learn the basics. 
1. Built in datatypes and how to perform common operations on them.
2. Internals of dicts and sets

