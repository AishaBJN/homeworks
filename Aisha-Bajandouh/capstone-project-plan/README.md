# ArtChill

## Description:
it's a website show's a canva page, on top will have a bar that have tools for drawing like (pin, brush, colors palette , eraser) and in the right side will have a music player like (youtube music, soundcloud or spotify) or user can upload his/her own fav music. also there will be a note section so user can write a note to him/her self or a note about the drawing 

## ERD Diagram 
![ERD for my Database](./Pic/ERD.png)

## RESTful Routing Table
### Server:-

| Method | URL                                  | Description         |
|--------|--------------------------------------|---------------------|
| POST   |/api/drawings/                        | to save drawing     |
|        |/api/tracks/                          | to save track       |
|        |/api/drawings/:drawid/notes           | to save note        |
| GET    |/api/drawings                         | get all drawing     |
|        |/api/tracks                           | get all tracks      |
|        |/api/drawings/:drawid/notes           | get all notes       |
| GET    |/api/drawings/:drawid                 | get one drawing     |
|        |/api/tracks/:trackid                  | get one track       |
|        |/api/drawings/:drawid/notes/:noteid   | get one track       |
| PATCH  |/api/drawings/:drawid                 | update a drawing    |
|        |/api/tracks/:trackid                  | update a track info |
|        |/api/drawings/:drawid/notes/:noteid   | update a note info  | 
| DELETE |/api/drawings/:drawid                 | delete a drawing    |
|        |/api/tracks/:trackid                  | delete a track      |
|        |/api/drawings/:drawid/notes/:noteid   | delete a note       |

### Client:-


| Page        | URL                           | Description                                      |
|-------------|-------------------------------|--------------------------------------------------|
|Home         |  /                            | main page includes canva - music player - toolbar|
|DrawingList  | /drawings                     | shows all user's drawings                        |
|DrawingDetail| /drawings/:drawid             | shows one drawing details                        |
|TrackList    | /tracks                       | shows all user's tracks                          |
|TrackDetail  | /tracks/:trackid              | shows one track details                          |
|NotesList    | /drawings/:drawid/notes       | shows notes for the drawing                      | 
 
## User Story 
- as a user i want to signup
- as a user i want to login
- as a user i want to choose prush and modify its size 
- as a user i want to choose pin and modify its size 
- as a user i want to choose eraser and modify its size 
- as a user i want to choose a color for the colors palette
- as a user i want to save my drawing 
- as a user i want to updating my drawing 
- as a user i want to delete my drawing 
- as a user i want to see a list of my drwings
- as a user i want to create new drawing 
- as a user i want to uploade my own music and play it 
- as a user i want to edite my music name and artist name 
- as a user i want to search in youtube music and play it 
- as a user i want to write a note for me or about my drawing 
- as a user i want to see all my notes for the drawing 
- as a user i want to edit my notes or delete it 



## Wireframes for the main pages 
### Home 
![Home Page](./Pic/Home.png)

### Drawing List 
![Drawing List Page](./Pic/DrowingList.png)

### Drowing Detail
![Drawing Detail Page](./Pic/DrawingDetails.png)

### NoteList 
![Note List Page](./Pic/Notelist.png)

### Track List 
![Track List Page](./Pic/TrackList.png)

### Track Detail
![Track Detail Page](./Pic/TrackDetail.png)



























