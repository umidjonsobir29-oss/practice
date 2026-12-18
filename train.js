function getReverse(str) {
    let result = "";
    for (let i = result.length - 1; i >= 0; i--) {
        result += str[i];
    };
    return result;
};
const natija = getReverse("hello");
console.log(natija);

//  TASK-F
// Yagona string argumentga ega findDoublers nomli function tuzing
// Agar stringda bittadan ortiq bir xil harflar ishtirok etgan bo'lsa
// true yokida false natija qaytarsin.
function findDoublers(str) {
    for (let i = 0; i < str.length; i++) {
        if (str.indexOf(str[i]) !== i) {
            return true;
        }
    }
    return false;
}

console.log(findDoublers("hello")); // true
console.log(findDoublers("world")); // false

// TASK - K
// Shunday function yozing, u string qabul qilsin va string ichidagi unli harflar sonini qaytarsin.
// MASALAN: countVowels("string") return 1;


function countVowels(str) {
    let count = 0;
    let vowels = "aeiou";

    for (let letter of str.toLowerCase()) {
        if (vowels.includes(letter)) {
            count++;
        }
    }

    return count;
}

console.log(countVowels("string")); // 1
console.log(countVowels("hello"));  // 2
console.log(countVowels("apple"));  // 2
