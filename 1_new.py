import java.util.Scanner;
import java.util.ArrayList;
import java.util.List;

public class GenericStorageDemo {
    public static void main(String[] args) {
        Storage<Integer> numbers = new Storage<>();
        numbers.addItem(10);
        numbers.addItem(20);
        System.out.println("Integer at index 1: " + numbers.getItem(1));

        Storage<String> words = new Storage<>();
        words.addItem("generic");
        words.addItem("storage");
        System.out.println("String at index 0: " + words.getItem(0));

        Storage<Person> people = new Storage<>();
        people.addItem(new Person("Alice", 30));
        people.addItem(new Person("Bob", 25));
        System.out.println("Person at index 1: " + people.getItem(1));
        System.out.println("People stored: " + people.getSize());
    }

    private static class Storage<T> {
        private final List<T> items = new ArrayList<>();

        public void addItem(T item) {
            items.add(item);
        }

        public T getItem(int index) {
            return items.get(index);
        }

        public int getSize() {
            return items.size();
        }
    }

    private static class Person {
        private final String name;
        private final int age;

        private Person(String name, int age) {
            this.name = name;
            this.age = age;
        }

        @Override
        public String toString() {
            return "Person{name='" + name + "', age=" + age + "}";
        }
    }
}