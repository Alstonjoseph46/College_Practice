 class Person {
    String role = "Person";
    String name;

    // Parent constructor
    Person(String name) {
        this.name = name;
        System.out.println("Person constructor called");
    }

    // Parent method
    void intro() {
        System.out.println("Person.intro(): Hello, I am " + name);
    }
}

class Student extends Person {
    String role = "Student"; // hides parent's 'role'

    // Child constructor
    Student(String name) {
        super(name); // 1) Call parent constructor
        System.out.println("Student constructor called");
    }

    @Override
    void intro() {
        super.intro(); // 2) Call parent version of intro()
        System.out.println("Student.intro(): I am studying in TY BBA(CA)");
        // 3) Access parent variable when child has a variable with same name
        System.out.println("Accessing roles -> child role: " + role + ", parent role: " + super.role);
    }
}

public class SuperKeywordDemo {
    public static void main(String[] args) {
        Student s = new Student("Alston");
        s.intro();
    }
}
