#include <iostream>
#include <optional>
using namespace std;
class Node {
public:
    int val;
    Node* next;

    Node(int val): val(val), next(nullptr){};

    int get_val() {
        return val;
    };

    void set_val(int new_val) {
        val=new_val;
    };

    Node* get_next() {
        return next;
    }

    void set_next(Node* new_next) {
        next=new_next;
    }
};

class linked_list {
public:
    Node* head;

    linked_list(int val) {
        head= new Node(val);
        //new returns a pointer
    };

    void traverse() {
        Node* cur = head;
        while (cur!=nullptr)  {
            std::cout<<cur->get_val()<<std::endl;
            cur=cur->get_next();
        }
    };

    void add_right(int val) {
        Node* new_node = new Node(val);

        if (head == nullptr) {
            head = new_node;
            return;
        }

        Node* cur = head;

        while (cur->get_next() != nullptr) {
            cur = cur->get_next();
        }

        cur->set_next(new_node);
    };

    void add_left(int val) {
        Node* prev_head_p = head;
        head = new Node(val);
        head->set_next(prev_head_p);
    };

    void delete_right() {
        if (head == nullptr) {
            return;
        }
        Node* cur = head;
        Node* last_p = nullptr;
        while (cur->get_next() != nullptr) {
            last_p = cur;
            cur=cur->get_next();
        };
        delete cur;
        cur=nullptr;
        if (last_p != nullptr) {
            last_p->set_next(nullptr);
        };
    };

    void delete_left() {
        if (head == nullptr) {
            return;
        }

        Node* successor = head->get_next();
        delete head;
        head = successor;
    };
};

int main() {
    linked_list ll(1);
    ll.add_right(1);
    ll.add_right(2);
    ll.add_right(3);
    ll.add_left(0);
    ll.traverse();
    ll.delete_right();
    ll.delete_left();
    ll.traverse();
//At this point memories allocated by new is not released yet, i can use unique ptr or manually use delete here
}