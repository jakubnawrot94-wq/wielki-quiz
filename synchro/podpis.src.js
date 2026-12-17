import {schnorr} from '@noble/curves/secp256k1.js';
import {bytesToHex as H,hexToBytes as B} from '@noble/curves/utils.js';
self.onmessage=e=>{const[n,k,L]=e.data;try{self.postMessage([n,k&&!L?H(schnorr.getPublicKey(B(k))):L.map(m=>H(schnorr.sign(B(m),B(k))))])}catch(x){self.postMessage([n,null,String(x)])}};
