import java.util.ArrayList;
import java.util.List;
import java.util.Scanner;

class Movie {
    String title;
    String genre;

    public Movie(String title, String genre) {
        this.title = title;
        this.genre = genre;
    }
}

public class rec {
    
    public static final String RESET = "\u001B[0m";
    public static final String CYAN = "\u001B[36m";
    public static final String YELLOW = "\u001B[33m";
    public static final String GREEN = "\u001B[32m";
    public static final String RED = "\u001B[31m";
    public static final String BOLD = "\u001B[1m";

    public static void main(String[] args) {
        List<Movie> movieDatabase = new ArrayList<>();

        
        movieDatabase.add(new Movie("The Dark Knight", "Action"));
        movieDatabase.add(new Movie("Avengers: Endgame", "Action"));
        movieDatabase.add(new Movie("The Hangover", "Comedy"));
        movieDatabase.add(new Movie("Superbad", "Comedy"));
        movieDatabase.add(new Movie("Inception", "Sci-Fi"));
        movieDatabase.add(new Movie("Interstellar", "Sci-Fi"));
        movieDatabase.add(new Movie("The Conjuring", "Horror"));
        movieDatabase.add(new Movie("IT", "Horror"));
        movieDatabase.add(new Movie("The Notebook", "Romance"));
        movieDatabase.add(new Movie("La La Land", "Romance"));
        movieDatabase.add(new Movie("Toy Story", "Animation"));
        movieDatabase.add(new Movie("Finding Nemo", "Animation"));
        movieDatabase.add(new Movie("The Godfather", "Drama"));
        movieDatabase.add(new Movie("Parasite", "Drama"));

        Scanner sc = new Scanner(System.in);
        
        System.out.println(CYAN + BOLD + "================================================" + RESET);
        System.out.println(CYAN + BOLD + "          SMART MOVIE RECOMMENDATION            " + RESET);
        System.out.println(CYAN + BOLD + "================================================" + RESET);
        
        System.out.println(YELLOW + "Available Genres: Action, Comedy, Sci-Fi, Horror, Romance, Animation, Drama" + RESET);
        System.out.print("\nEnter your favorite Genre: ");
        String userPreference = sc.nextLine();

        System.out.println("\n" + GREEN + "Searching for '" + userPreference + "' movies..." + RESET);
        System.out.println("------------------------------------------------");
        System.out.printf(BOLD + "%-25s | %-15s\n" + RESET, "Movie Title", "Genre");
        System.out.println("------------------------------------------------");

        boolean found = false;
        for (Movie movie : movieDatabase) {
            
            if (movie.genre.equalsIgnoreCase(userPreference)) {
                System.out.printf("%-25s | %-15s\n", movie.title, movie.genre);
                found = true;
            }
        }

        if (!found) {
            System.out.println(RED + "No movies found for this genre. Please try again!" + RESET);
        }
        
        System.out.println("------------------------------------------------");
        sc.close();
    }
}