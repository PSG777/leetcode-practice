#include <stdio.h>
#include <stdlib.h>

/*
Define the node structure
struct ListNode {
    int val;
    struct ListNode* next;
};
*/

// Utility function to create a new node
struct ListNode* createNode(int val) {
    struct ListNode* newNode = (struct ListNode*)malloc(sizeof(struct ListNode));
    if (newNode == NULL) {
        fprintf(stderr, "Memory allocation failed\n");
        exit(1);
    }
    newNode->val = val;
    newNode->next = NULL;
    return newNode;
}

// Function to add two numbers represented by linked lists
struct ListNode* addTwoNumbers(struct ListNode* l1, struct ListNode* l2) {
    struct ListNode dummy;  // Dummy node to simplify code
    struct ListNode* l3 = &dummy;
    dummy.next = NULL;  // Properly initialize the dummy node
    int carry = 0;

    while (l1 != NULL || l2 != NULL || carry) {
        int sum = carry;
        if (l1 != NULL) {
            sum += l1->val;
            l1 = l1->next;
        }
        if (l2 != NULL) {
            sum += l2->val;
            l2 = l2->next;
        }

        carry = sum / 10;
        l3->next = createNode(sum % 10);
        l3 = l3->next;
    }

    return dummy.next;  // Return the head of the resultant list
}

